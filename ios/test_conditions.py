"""Check emitted plist branching using Shortcuts' numeric operator table."""
import re, unittest, plistlib
from build import workflow

def taken(p, value):
    has_value = value is not None and value != '' and value != []
    return {100:has_value,101:not has_value}[p['WFCondition']]

class Guards(unittest.TestCase):
    def setUp(self):
        self.actions=plistlib.loads(plistlib.dumps(workflow))['WFWorkflowActions']
        self.params=[a['WFWorkflowActionParameters'] for a in self.actions]
    def test_share_reaches_post(self):
        regex=self.params[0]['WFMatchTextPattern']
        guard=self.params[1]
        self.assertEqual(guard['WFInput']['Variable']['Value']['OutputUUID'],self.params[0]['UUID'])
        self.assertTrue(self.actions[2]['WFWorkflowActionIdentifier'].endswith('.alert'))
        self.assertTrue(self.actions[3]['WFWorkflowActionIdentifier'].endswith('.exit'))
        self.assertEqual(self.params[4]['GroupingIdentifier'],guard['GroupingIdentifier'])
        self.assertTrue(self.params[7]['WFURL'].endswith('/api/inspect'))
        for url in ['https://vt.tiktok.com/ZSswNWY9g/', 'https://www.tiktok.com/@name/video/123?x=1&y=2','https://v.douyin.com/abc/']:
            for shared in (url,'Xem video đầy đủ ngay! '+url+' TikTok'):
                result=re.findall(regex,shared)
                self.assertFalse(taken(guard,result),shared)
                self.assertEqual(result[0],url)
        for shared in ('','Xem video đầy đủ ngay!', 'https://vt.tiktok.com.example.org/a'):
            self.assertTrue(taken(guard,re.findall(regex,shared)))
    def test_required_values(self):
        checked=0
        for i,p in enumerate(self.params):
            if p.get('WFCondition') not in (100,101):continue
            alert=self.params[i+1].get('WFAlertActionMessage','')
            if not alert or 'trùng' in alert:continue
            checked+=1
            for val in [None,'',[]]:self.assertTrue(taken(p,val),alert)
            for val in ['abc',True,1,[1]]:self.assertFalse(taken(p,val),alert)
        self.assertGreaterEqual(checked,10)
    def test_file_and_duplicate_branches(self):
        seen=set()
        for i,p in enumerate(self.params):
            pattern=p.get('WFMatchTextPattern')
            if not pattern:continue
            if pattern=='^json$':cases=[('json',True),('mp4',False)]
            elif 'Ảnh' in pattern and '(?=' in pattern:cases=[('Ảnh 1\nẢnh 1',True),('Ảnh 1\nẢnh 2',False)]
            elif pattern in ('^mp4$','^m4a$','^zip$','^(jpe?g|png|webp)$'):
                cases=[('jpg' if 'png' in pattern else pattern[1:-1],False),('json',True),('',True)]
            else:continue
            seen.add(pattern)
            for value,expected in cases:
                self.assertEqual(taken(self.params[i+1],re.findall(pattern,value)),expected,pattern)
        self.assertEqual(len(seen),6)
