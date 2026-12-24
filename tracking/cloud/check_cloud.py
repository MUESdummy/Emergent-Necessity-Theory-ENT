import base64
from datetime import datetime, timedelta, timezone
import hashlib
import io
import json
from pathlib import Path
import unittest

import boto3
from botocore.response import StreamingBody
from botocore.stub import Stubber

import runner as r


class Cloud(unittest.TestCase):
    def setUp(self):
        self.c = json.loads(Path(__file__).with_name("example.json").read_bytes())
        self.raw = json.dumps(dict(format=1, state="review_required", project="SERI",
                              files={"private.tsv": {"bytes": 4, "sha256": "a"*64}})).encode()
        self.digest = hashlib.sha256(self.raw).hexdigest()
        self.body = r.summarize(self.raw, self.digest, "SERI")
        self.sha = hashlib.sha256(self.body)
        self.checksum = base64.b64encode(self.sha.digest()).decode()
        self.dest = r.address(self.c, self.digest)

    def stub(self, service):
        client = boto3.client(service, region_name="us-east-1", aws_access_key_id="dummy",
                              aws_secret_access_key="dummy")
        mock = self.enterContext(Stubber(client))
        self.addCleanup(mock.assert_no_pending_responses)
        return client, mock

    def test_redaction(self):
        self.assertNotIn(b"private.tsv", self.body)
        with self.assertRaises(ValueError):
            r.summarize(self.raw + b" ", self.digest, "SERI")
        with self.assertRaises(ValueError):
            r.summarize(self.raw, self.digest, "ENT")
        r.validate(self.c)
        with self.assertRaises(ValueError):
            r.validate(dict(self.c, image="latest"))

    def get(self, mock, days=1):
        until = datetime.now(timezone.utc) + timedelta(days=days)
        mock.add_response("get_object", dict(Body=StreamingBody(io.BytesIO(self.body), len(self.body)),
                          ObjectLockMode="GOVERNANCE", ObjectLockRetainUntilDate=until,
                          VersionId="V", ChecksumSHA256=self.checksum),
                          dict(self.dest, VersionId="V", ChecksumMode="ENABLED"))

    def test_locked_write(self):
        client, mock = self.stub("s3")
        mock.add_response("get_public_access_block", dict(PublicAccessBlockConfiguration=dict.fromkeys(r.BLOCKS, True)))
        mock.add_response("get_bucket_policy_status", dict(PolicyStatus=dict(IsPublic=False)))
        mock.add_response("get_bucket_versioning", dict(Status="Enabled"))
        mock.add_response("get_object_lock_configuration", dict(ObjectLockConfiguration=dict(
            ObjectLockEnabled="Enabled", Rule=dict(DefaultRetention=dict(Mode="GOVERNANCE", Days=7)))))
        mock.add_response("put_object", dict(VersionId="V"),
                          dict(self.dest, Body=self.body, ContentType="application/json",
                               IfNoneMatch="*", ChecksumAlgorithm="SHA256", ChecksumSHA256=self.checksum))
        self.get(mock)
        r.store(client, self.dest, self.body)

    def test_stop_unsafe(self):
        client, mock = self.stub("s3")
        mock.add_response("get_public_access_block", dict(PublicAccessBlockConfiguration={}))
        with self.assertRaises(ValueError):
            r.store(client, self.dest, self.body)
        self.get(mock, -1)
        with self.assertRaises(ValueError):
            r.check(client, self.dest, "V", self.sha.hexdigest())
        self.get(mock)
        with self.assertRaises(ValueError):
            r.check(client, self.dest, "V", "0"*64)

    def test_queue(self):
        client, mock = self.stub("batch")
        c = self.c
        for command in (["unexpected"], r.COMMAND):
            q = dict(jobQueueName="receipts", jobQueueArn=c["queue"], state="ENABLED",
                     priority=1, status="VALID", tags={"ReceiptOnly": "true"}, computeEnvironmentOrder=[])
            mock.add_response("describe_job_queues", dict(jobQueues=[q]))
            task = dict(image=c["image"], command=command, readonlyRootFilesystem=True,
                        networkConfiguration=dict(assignPublicIp="DISABLED"))
            job = dict(jobDefinitionName="verify", jobDefinitionArn=c["definition"], revision=1,
                       type="container", status="ACTIVE", platformCapabilities=["FARGATE"],
                       containerProperties=task)
            mock.add_response("describe_job_definitions", dict(jobDefinitions=[job]))
            if command != r.COMMAND:
                with self.assertRaises(ValueError):
                    r.submit(client, c, self.digest, "V", self.sha.hexdigest())
            else:
                mock.add_response("submit_job", {"jobId": "job-example", "jobName": "verify-"+self.digest[:20]},
                    dict(jobName="verify-"+self.digest[:20],jobQueue=c["queue"],jobDefinition=c["definition"],
                         retryStrategy={"attempts": 1},timeout={"attemptDurationSeconds":300},
                         parameters=dict(digest=self.digest,version="V",checksum=self.sha.hexdigest())))
                self.assertEqual(r.submit(client,c,self.digest,"V",self.sha.hexdigest()), "job-example")
