import json, collections
REF={"99213":200,"85025":50,"80053":80}
def check(bill):
 flags=[]; seen=collections.Counter((i['code'],i['price']) for i in bill['items'])
 for i in bill['items']:
  if seen[(i['code'],i['price'])]>1 and 'duplicate' not in flags: flags.append('duplicate')
  if i['code'] in REF and i['price']>REF[i['code']]*2: flags.append('inflated')
 return sorted(set(flags))
if __name__=='__main__':
 bills=json.load(open('sample_bills.json')); ok=sum(check(b)==sorted(b['expected']) for b in bills)
 print(f"{ok}/{len(bills)} correct")
 for b in bills: print(b['id'],check(b),'expected',b['expected'])
