# per 100 g: kJ,kcal,fat,sat,carb,sug,prot,salt ; source
B={
 'water':([0]*8,'water'),
 'sugar':([1700,400,0,0,100,100,0,0],'granulated sugar (supplier spec class)'),
 'brownsugar':([1611,380,0,0,98,97,0,0.1],'dark soft brown sugar — generic'),
 'salt':([0,0,0,0,0,0,0,100],'table salt'),
 'vinegar':([92,22,0,0,2.0,1.5,0.1,1.0],'Tazaki E3320 Rice Vinegar Pro'),
 'soy':([v/1.15 for v in [200,47,0,0,4.1,0.4,7.0,11.4]],'Tazaki YK70401 Yutaka GF reduced-salt soy (per 100 ml ÷1.15 density)'),
 'sesoil':([3404,828,92,11,0,0,0,0],'Tazaki E0600A Kadoya sesame oil'),
 'mirin':([1304,312,0,0,78,58,0.06,0.2],'Tazaki E0010 Mirin Fu'),
 'honey':([1306,307,0,0,76.5,76.5,0.4,0.02],'Leathams JAM009 blossom honey'),
 'agave':([1297,310,0.5,0,76,68,0.1,0.01],'agave syrup — generic reference'),
 'yuzu':([113,27,0,0,7.2,0,0.4,8.38],'Tazaki E0519 JA yuzu seasoning with salt'),
 'yuzu100':([88,21,0.1,0,5.6,0.4,0.5,0],'pure yuzu juice — generic reference'),
 'lemon':([92,22,0.2,0,6.6,2.5,0.4,0],'lemon juice — generic reference'),
 'ginger':([188,44,0.8,0.2,8.1,1.7,1.8,0.03],'Worldwide Catering fresh ginger'),
 'garlic':([623,149,0.5,0.1,30.9,1.0,6.4,0.04],'garlic — generic reference'),
 'pomace':([3700,900,100,15,0,0,0,0],'pomace olive oil — generic reference'),
 'xanthan':([0]*8,'xanthan gum (negligible at 0.1–0.5%)'),
 'sriracha':([402,95,1.7,0.4,18,18,1.3,5.1],'Leathams SCE068 sriracha'),
 'sweetchilli':([679,162,0.2,0,38,35,0.2,2.6],'Tazaki YK70408 Yutaka sweet chilli'),
 'hellmanns':([2170,519,55.7,4.7,5.3,3.4,1.0,1.58],'Hellmann\'s Real Mayonnaise (Worldwide spec)'),
 'veganmayo':([2482,603,57,3.7,8.7,2.5,0.1,1.0],'Leathams VEG131 vegan mayonnaise'),
 'masago':([439,105,0.1,0,16,16,10,4.4],'True World MASO200 masago'),
 'wasabi':([1072,256,9.2,2.9,39,8.2,3.8,5.4],'Tazaki YK70896 Yutaka wasabi paste'),
 'miso':([785,188,6.1,0.9,19.9,10.5,11.1,12.0],'Tazaki D3407 Hikari Shinshu miso'),
 'lkkcg':([360,86,0.9,0.2,14,13,2.3,10.8],'Tazaki C3250 LKK chilli garlic sauce'),
 'sushiraw':([1504,354,0.4,0.1,80.4,0.2,6.7,0.013],'Tazaki Yutaka sushi rice (J3520/YK03505)'),
 'brownraw':([1427,341,1.9,0,77,0,7.5,0.02],'Tazaki YK04029 Yutaka brown rice'),
 'quinoaraw':([1586,372,5.2,0,66.1,4.3,16.2,0],'Leathams Merchant Gourmet white quinoa'),
 'cucumber':([60,14,0.6,0,1.2,1.2,1.0,0.01],'Worldwide Catering cucumber'),
 'redcab':([89,21,0.3,0,3.7,3.3,1.1,0.02],'Worldwide Catering red cabbage'),
 'whitecab':([105,25,0.1,0,3.3,3.2,1.3,0.05],'white cabbage — generic reference'),
 'chinese':([51,12,0.2,0,1.4,1.4,1.0,0.02],'Chinese leaf — generic reference'),
 'parsley':([142,34,1.3,0.2,2.7,2.3,3.0,0.08],'parsley — generic reference'),
 'carrot':([146,34,0.4,0.1,7.7,7.2,0.5,0.0675],'Worldwide Catering carrots'),
 'iceberg':([48,11,0.1,0.03,1.4,1.4,1.2,0.0225],'Worldwide Catering iceberg'),
 'spring':([151,35,0,0,8.5,8.5,0.9,0.03],'Worldwide Catering spring onion'),
 'coriander':([74,18,0.5,0,1.2,0.9,2.1,0.115],'Worldwide Catering coriander'),
 'apple':([243,58,0.2,0,10.8,9.6,0.4,0],'Granny Smith apple — generic reference'),
 'crab':([644,153,5.4,0.5,17,3.5,9.8,1.98],'True World CRAB400 crab sticks'),
 'tunaraw':([378,89,0.4,0.2,0,0,21,0.57],'True World PROM600 red tuna cubes'),
 'prawnraw':([268,64,0.39,0.1,1.1,0,14.1,1.08],'True World PRAWNPND P&D prawns'),
 'avocado':([899.6,214.6,19.19,3.2,8.51,0,1.96,0.009],'Leathams VEG121 chunky avocado'),
 'sesame':([2190,528,41,6.9,18,2.4,22,0.07],'Tazaki YK01573/YK01575 Yutaka sesame'),
}
def mix(parts,yield_g=None):
  tot=[0]*8; w=0
  for k,g in parts:
    v=B[k][0] if isinstance(k,str) else k
    for i in range(8): tot[i]+=v[i]*g/100
    w+=g
  d=yield_g or w
  return [x*100/d for x in tot]
R={}
R['ricedress_old']=mix([('vinegar',10000),('salt',2000),('sugar',5000)])
R['newricedress']=mix([('agave',150),('yuzu',60),('water',200),('soy',350)])
cooked=mix([('sushiraw',3000),('water',3000)],6000)
R['readysushi']=mix([(cooked,6000),(R['ricedress_old'],600)])
cb=mix([('brownraw',3000),('water',4000)],5000)
R['readybrown']=mix([(cb,5000),(R['ricedress_old'],600)])
R['quinoa']=mix([('quinoaraw',2000),('water',4000)],5514)
honslaw=mix([('redcab',150),('chinese',400),('parsley',50),('carrot',100),('iceberg',300)])
slawdress=mix([('salt',80),('sugar',250),('vinegar',1350),('soy',400),('sesoil',400)])
R['vegslaw']=mix([(honslaw,1000),(slawdress,200)])
gingerjuice=B['ginger'][0]
R['sesamesoy']=mix([('sesoil',2000),('soy',6000),(gingerjuice,450),('vinegar',900),('sugar',1500),('water',1500),('xanthan',10)])
honeytub=B['honey'][0]
R['sriracha']=mix([('hellmanns',850),('sriracha',200),('water',150),('masago',35),('yuzu',35),('soy',30),(honeytub,60)])
R['teriyaki']=mix([('soy',4000),('brownsugar',800),('sesoil',100),('water',300),('sugar',2000),('vinegar',1000),('xanthan',5)])
R['wasabimayo']=mix([('wasabi',120),('water',190),('veganmayo',500),('soy',75),('vinegar',100)])
cgpaste=mix([('lkkcg',2130)],2066.1)
R['chilligarlic']=mix([('water',1690),('soy',1020),('sesoil',1100),('xanthan',6),(honeytub,1380),(cgpaste,4420)])
R['misoyuzu']=mix([('soy',340),('sugar',600),('water',2400),('xanthan',10),('yuzu',600),('miso',1000),('lemon',140)])
R['gingersoy']=mix([(gingerjuice,1800),('vinegar',1400),('soy',700),('sugar',370),('sesoil',280),('xanthan',20)])
shoyu=mix([('sesoil',100),('soy',410),('mirin',170)])
tmar=mix([('ginger',15),('sriracha',65),(shoyu,500)])
R['tuna']=mix([('tunaraw',1000),('spring',10),(tmar,100)])
swsauce=mix([('vinegar',200),('soy',120),('sweetchilli',400),('garlic',60),('pomace',160),('sriracha',25),('coriander',25),('ginger',80),(honeytub,200)])
boiled=mix([('prawnraw',1000)],690)
R['swicy']=mix([(boiled,500),(swsauce,160)])
R['crab']=mix([('crab',1000),('spring',50),('hellmanns',200),('soy',50),('yuzu100',10),('salt',6),('apple',150)])
R['avocado']=mix([('salt',10),('lemon',36),('avocado',1100)])
sunodress=mix([(gingerjuice,100),('vinegar',1800),('salt',350)])
R['sunomono']=mix([('cucumber',3000),(sunodress,300)])
pjrc=mix([('vinegar',1000),('sugar',300),('salt',50),('lemon',175)])
R['redcab']=mix([('redcab',1000),(pjrc,250)])
sesmix=B['sesame'][0]
sesdress=mix([('vinegar',300),('soy',200),('sugar',150),('sesoil',200),('water',200),('salt',5),(sesmix,30),('veganmayo',100),('lemon',20)])
R['jps']=mix([('whitecab',1000),(sesdress,300)])
import json
print(json.dumps({k:[round(x,3) for x in v] for k,v in R.items()},indent=0))

# ---- extra batches for warm bowls / ramen / sides / sushi ----
B.update({
 'javacurry':([2234,534,36.1,22.3,45.9,16.6,6.34,7.37],'Tazaki F0553 House Java curry mix'),
 'gochujang':([934,223,2.4,0.3,45,37,3.4,5.7],'Tazaki YK70416 Yutaka gochujang'),
 'paitanconc':([857,206,14,1.2,12,4.9,7.6,12.5],'Tazaki C1036 Somi ramen soup paitan'),
 'mushroom':([960,226,0.3,0.05,52,19,4.3,38.2],'Tazaki F0226 LKK mushroom seasoning'),
 'egg':([535,128,8.8,2.9,0,0,12.3,0.63],'Fresh U boiled eggs spec'),
 'beefraw':([1623,388,36.2,15.4,0,0,14.4,0.12],'beef karubi (short plate) — generic reference, no spec on file'),
 'karaageraw':([838,200,7.5,4.5,14.5,0,17.6,1.33],'True World KARAAGE1 karaage chicken'),
 'mirin2':([1304,312,0,0,78,58,0.06,0.2],'mirin'),
 'kewpie':([2778,664,72.2,8.5,0.6,0.3,2.4,1.7],'Tazaki F0645 Kewpie mayonnaise'),
 'panko':([1510,361,0.7,0.31,82,0,6.8,0.001],'Tazaki J4100 GF rice panko'),
 'salmon':([932,224,16,3,0,0,20,0.1],'True World salmon'),
})
cookedHS=mix([('sushiraw',1000),('water',900)],1700)
hsdress=mix([('vinegar',2500),('salt',600),('sugar',1800),('mirin',300)])
R['hsrice']=mix([(cookedHS,1700),(hsdress,200)])
R['curry']=mix([('javacurry',300),('water',1400)],1445)
R['sweetgoch']=mix([('vinegar',100),('soy',100),('sweetchilli',700),('gochujang',150),(R['chilligarlic'],200),('water',300),('xanthan',2)])
R['sweetmiso']=mix([('miso',1000),('vinegar',600),('soy',500),('sugar',875),('sesoil',90)])
R['paitan']=mix([('paitanconc',1000),('water',8500),('soy',500)],9500)
R['misosoup']=mix([('miso',200),('water',2000),('mushroom',10)])
R['shoyu']=mix([('sesoil',100),('soy',410),('mirin',170)])
R['mayakdress']=mix([('soy',350),('water',600),('sugar',230),('vinegar',100),('sesoil',15)])
R['beef']=mix([('beefraw',500)],450)
R['karaage']=mix([('karaageraw',1000)],880)
R['spicysalmon']=mix([('hellmanns',100),('sriracha',100),('salmon',1000)])
R['boiledprawn']=mix([('prawnraw',1000)],690)
print('EXTRA'); print(json.dumps({k:[round(x,3) for x in R[k]] for k in ['hsrice','curry','sweetgoch','sweetmiso','paitan','misosoup','shoyu','mayakdress','beef','karaage','spicysalmon','boiledprawn']}))
