"""Compare production with a requested ENT commit and inspect each public plugin result."""
from argparse import ArgumentParser
from urllib.request import Request, urlopen
import json
import re
import time

API = 'https://api.netlify.com/api/v1/'
SITE = 'sites/emergent-necessity.netlify.app'
URL = 'https://emergent-necessity.org'
NOTICE = '@21yunbox/netlify-plugin-21yunbox-deploy-to-china-cdn'
REQUIRED = {'@netlify/angular-runtime', '@netlify/plugin-emails', '@netlify/plugin-lighthouse',
            'baseline-buildhooks', 'neon-buildhooks', 'netlify-plugin-html-validate'}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def fetch(route):
    request = Request(API + route, headers={'Cache-Control': 'no-cache', 'Accept': 'application/json'})
    with urlopen(request, timeout=15) as response:
        require(response.status == 200 and response.geturl() == API + route, 'unexpected API destination')
        return json.load(response)


def production(site, commit):
    require(site['name'] == 'emergent-necessity' and site['ssl_url'] == URL, 'project identity')
    deploy = site.get('published_deploy') or {}
    require(deploy.get('commit_ref') == commit, 'production differs from requested revision')
    require(deploy['context'] == 'production' and deploy['branch'] == 'main', 'wrong context')
    require(deploy['state'] == 'ready' and deploy.get('published_at'), 'publication incomplete')
    require(deploy.get('plugin_state') == 'success', 'plugin aggregate incomplete or unsuccessful')
    require(re.fullmatch('[0-9a-f]{24}', deploy['id']), 'unexpected deployment identifier')
    return deploy['id']


def check(commit, get=fetch):
    require(re.fullmatch('[0-9a-f]{40}', commit), 'full commit required')
    site = get(SITE)
    did = production(site, commit)
    runs = get('deploys/' + did + '/plugin_runs')
    packages = {r['package'] for r in runs}
    require(len(packages) == len(runs), 'duplicate result')
    require(packages in (REQUIRED, REQUIRED | {NOTICE}), 'changed plugin inventory')
    for run in runs:
        require(run['deploy_id'] == did and run['site_id'] == site['id'], 'wrong deployment or site')
        require(run['state'] == 'success' and run.get('version'), 'missing version or unsuccessful hook')
        if run['package'] == NOTICE:
            require(run['version'] == '1.1.1', 'review legacy uploader version')
    current = get(SITE)
    require(production(current, commit) == did and current['id'] == site['id'], 'publication changed')
    return dict(commit=commit, deploy=did, verified_hooks=len(runs),
                retired_uploader='notice only' if NOTICE in packages else 'absent',
                scope='Build results only. No evidence of delivery by a secondary CDN.')


def controls():
    sha, did = 'a' * 40, 'b' * 24
    deploy = dict(id=did, commit_ref=sha, branch='main', context='production', state='ready',
                  published_at='test', plugin_state='success')
    site = dict(id='test', name='emergent-necessity', ssl_url=URL, published_deploy=deploy)
    rows = [dict(package=p, state='success', version='1.1.1', deploy_id=did, site_id='test')
            for p in [NOTICE] + sorted(REQUIRED)]

    def replay(records=rows, before=deploy, after=deploy):
        responses = iter([dict(site, published_deploy=before), records, dict(site, published_deploy=after)])
        return check(sha, lambda _: next(responses))

    require(replay()['verified_hooks'] == 7 and replay(rows[1:])['retired_uploader'] == 'absent', 'positive case')
    cases = [dict(records=rows[:-1]), dict(records=rows + rows[:1]),
             dict(before=dict(deploy, plugin_state='none')), dict(before=dict(deploy, plugin_state='failed_plugin')),
             dict(before=dict(deploy, commit_ref='c'*40)), dict(before=dict(deploy, context='deploy-preview')),
             dict(after=dict(deploy, id='c'*24))]
    for field in (dict(site_id='other'), dict(deploy_id='other'), dict(state='failed_plugin'),
                  dict(version='1.0.7'), dict(package='unexpected')):
        cases.append(dict(records=[dict(rows[0], **field)] + rows[1:]))
    for case in cases:
        try:
            replay(**case)
        except ValueError:
            continue
        raise ValueError('failed to reject a constructed control')
    print('Two acceptable inventories checked and', len(cases), 'negative cases rejected.')


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('commit', nargs='?')
    cli.add_argument('--wait', type=int, default=0, choices=range(361), metavar='SECONDS')
    args = cli.parse_args()
    controls()
    if args.commit:
        deadline = time.monotonic() + args.wait
        while True:
            try:
                print(json.dumps(check(args.commit)))
                break
            except (KeyError, ValueError, OSError, TypeError) as exc:
                if time.monotonic() >= deadline:
                    raise SystemExit('Publication requires review: ' + type(exc).__name__ +
                                     (' ' + str(exc) if type(exc) is ValueError else ''))
                time.sleep(12)
