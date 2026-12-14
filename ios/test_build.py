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
        self.assertEqual(sum(p['WFURL']==API+'inspect' for p in calls),1)
        for p in calls:
            self.assertTrue(p['WFURL'].startswith(API))
            self.assertEqual(p['WFHTTPMethod'],'POST')
            fields=p['WFJSONValues']['Value']['WFDictionaryFieldValueItems']
            keys={x['WFKey']['Value']['string']:x for x in fields}
            self.assertIn('url',keys)
            if 'download/' in p['WFURL']:self.assertIn('snapshotId',keys)
            if 'index' in keys:self.assertEqual(keys['index']['WFItemType'],3)
            if 'indices' in keys:
                for x in keys['indices']['WFValue']['Value']:self.assertEqual(x['WFItemType'],3)
    def test_indices(self):
        patterns=[a['WFWorkflowActionParameters']['WFMatchTextPattern'] for a in A if a['WFWorkflowActionIdentifier'].endswith('.text.match')]
        group=next(p for p in patterns if '{0,2}' in p)
        dup=next(p for p in patterns if 'Ảnh' in p and '(?=' in p)
        for ids in [[1],[7,2,14],[5,9],list(range(1,16)),list(range(1,35))]:
            s='\n'.join('Ảnh '+str(i) for i in ids)
            self.assertFalse(re.search(dup,s))
            self.assertTrue(re.search(dup,s+'\nẢnh '+str(ids[0])))
            groups=re.findall(group,s)
            self.assertEqual(len(groups),(len(ids)+2)//3)
            self.assertEqual([int(i) for g in groups for i in re.findall('[0-9]+',g)],ids)
