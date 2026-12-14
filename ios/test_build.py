import unittest,plistlib,re
from build import workflow,A,API

class Workflow(unittest.TestCase):
    def test_references(self):
        seen=set();stack=[]
        def walk(v):
            if isinstance(v,list):
                for x in v:walk(x)
            elif isinstance(v,dict):
                if 'OutputUUID' in v:self.assertIn(v['OutputUUID'],seen)
                for x in v.values():walk(x)
        for a in plistlib.loads(plistlib.dumps(workflow))['WFWorkflowActions']:
            p=a['WFWorkflowActionParameters']
            walk(p)
            self.assertNotIn(p['UUID'],seen);seen.add(p['UUID'])
            if 'GroupingIdentifier' in p:
                g=p['GroupingIdentifier']
                if p['WFControlFlowMode']==0:stack.append(g)
                else:
                    self.assertEqual(stack[-1],g)
                    if p['WFControlFlowMode']==2:stack.pop()
        self.assertFalse(stack)
    def test_requests(self):
        calls=[a['WFWorkflowActionParameters'] for a in A if a['WFWorkflowActionIdentifier'].endswith('.downloadurl')]
        self.assertEqual(sum(p['WFURL']==API+'inspect' for p in calls),2)
        self.assertEqual(sum(p['WFHTTPMethod']=='GET' for p in calls),1)
        for p in calls:
            if p['WFHTTPMethod']=='GET':
                self.assertFalse('WFJSONValues' in p)
                continue
            self.assertTrue(p['WFURL'].startswith(API))
            self.assertEqual(p['WFHTTPMethod'],'POST')
            fields=p['WFJSONValues']['Value']['WFDictionaryFieldValueItems']
            keys={x['WFKey']['Value']['string']:x for x in fields}
            if p['WFURL']==API+'download/videos':
                self.assertEqual(set(keys),{'urls'})
                continue
            self.assertIn('url',keys)
            if 'download/' in p['WFURL']:self.assertIn('snapshotId',keys)
            if 'index' in keys:self.assertEqual(keys['index']['WFItemType'],3)
            if 'indices' in keys:
                for x in keys['indices']['WFValue']['Value']:self.assertEqual(x['WFItemType'],3)
    def test_indices(self):
        patterns=[a['WFWorkflowActionParameters']['WFMatchTextPattern'] for a in A if a['WFWorkflowActionIdentifier'].endswith('.text.match')]
        group=next(p for p in patterns if isinstance(p,str) and '{0,2}' in p)
        dup=next(p for p in patterns if isinstance(p,str) and 'Ảnh' in p and '(?=' in p)
        for ids in [[1],[7,2,14],[5,9],list(range(1,16)),list(range(1,35))]:
            s='\n'.join('Ảnh '+str(i) for i in ids)
            self.assertFalse(re.search(dup,s))
            self.assertTrue(re.search(dup,s+'\nẢnh '+str(ids[0])))
            groups=re.findall(group,s)
            self.assertEqual(len(groups),(len(ids)+2)//3)
            self.assertEqual([int(i) for g in groups for i in re.findall('[0-9]+',g)],ids)
    def test_inputs(self):
        actions=[a['WFWorkflowActionIdentifier'].split('actions.')[-1] for a in A]
        self.assertNotIn('openurl',actions)
        self.assertEqual(actions[0],'text.match')
        self.assertFalse(set(actions)&{'ask','detect.link'})
        self.assertEqual(workflow['WFWorkflowNoInputBehavior']['Name'],'WFWorkflowNoInputBehaviorGetClipboard')
        self.assertIn('ActionExtension',workflow['WFWorkflowTypes'])
        first=A[0]['WFWorkflowActionParameters']['text']
        self.assertEqual(first['Value']['attachmentsByRange']['{0, 1}']['Type'],'ExtensionInput')
        for a in A:
            if a['WFWorkflowActionIdentifier'].endswith(('.text.match','.text.split')):
                self.assertEqual(a['WFWorkflowActionParameters']['text']['WFSerializationType'],'WFTextTokenString')
        pattern=next(a['WFWorkflowActionParameters']['WFMatchTextPattern'] for a in A if a['WFWorkflowActionIdentifier'].endswith('.text.match'))
        for link in ['https://v.douyin.com/xyz/','https://vt.tiktok.com/x/','https://www.tiktok.com/@name/photo/123?a=1&b=2']:
            for payload in [link,'https://example.com/\n'+link,'Xem video đầy đủ ngay! '+link+'  TikTok',link+'。','('+link+')']:
                self.assertEqual(re.findall(pattern,payload),[link])
        for link in ['http://v.douyin.com/abc/','https://vt.tiktok.com.fake.net/a','https://user@vt.tiktok.com/a','text']:
            self.assertFalse(re.search(pattern,link))
    def test_video_sources(self):
        patterns=[a['WFWorkflowActionParameters'].get('WFMatchTextPattern') for a in A]
        gate=next(p for p in patterns if isinstance(p,str) and p.startswith('^(tiktok|'))
        for source in ['tiktok','douyin']:self.assertTrue(re.fullmatch(gate,source))
        self.assertFalse(re.fullmatch(gate,'other'))
    def test_failure_paths(self):
        params=[a['WFWorkflowActionParameters'] for a in A]
        keys=[p['WFDictionaryKey'] for p in params if 'WFDictionaryKey' in p]
        for key in ['detectedType','items','index','snapshotId','downloadable','ok']:
            self.assertIn(key,keys)
        self.assertNotIn('detectType',keys)
        for i,a in enumerate(A):
            if a['WFWorkflowActionIdentifier'].endswith('.alert'):
                self.assertIsInstance(params[i]['WFAlertActionMessage'],str)
                self.assertTrue(A[i+1]['WFWorkflowActionIdentifier'].endswith('.exit'))
            if a['WFWorkflowActionIdentifier'].endswith('.downloadurl') and isinstance(params[i]['WFURL'],str) and '/download/' in params[i]['WFURL']:
                self.assertIn('WFMatchTextPattern',params[i+1])
                self.assertEqual(params[i+1]['text']['Value']['attachmentsByRange']['{0, 1}']['OutputUUID'],params[i]['UUID'])
