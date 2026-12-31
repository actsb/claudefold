"""Product pictures. Woo, 2026-12-31: real pictures only, never a drawn or AI-made one.
PHOTO = licensed photo in the profhlab.com media library. VIDEO = click-to-play YouTube video of that exact model
(id, poster frame, channel): the poster is a frame of the real product. No picture found: leave the name out, the card shows text only."""
BASE='https://profhlab.com/wp-content/uploads/'
_C='https://commons.wikimedia.org/wiki/File:';_L='https://creativecommons.org/licenses/'
def _p(f,ph,credit,page,lic,ln): return dict(img=BASE+'2026/12/'+f,ph=ph,credit=credit,src=_C+page,lic=_L+lic,licname=ln)
PHOTO={
'Apple AirPods Pro 3':_p('real26-airpods-pro-3.jpg','AirPods Pro 3','Burkhard Mücke','Airpods_Modell_Pro_3.jpg','by-sa/4.0/','CC BY-SA 4.0'),
'Samsung Galaxy Buds4 Pro':_p('real26-galaxy-buds4-pro.jpg','Galaxy Buds4 Pro','Dinkun Chen','SAMSUNG_Galaxy_S26_Ultra_%26_SAMSUNG_Galaxy_Buds4_Pro.jpg','by-sa/4.0/','CC BY-SA 4.0'),
'Apple AirPods 5':_p('real26-airpods-5.jpg','AirPods 5','Cheeseburgahhh','Fifth-generation_AirPods_in_their_charging_case.jpg','by-sa/4.0/','CC BY-SA 4.0'),
'Bose QuietComfort Ultra Earbuds (2nd Gen)':dict(img=BASE+'2026/12/real26-bose-qc-ultra-2.jpg',credit='Bose press kit'),
'Google Pixel Buds Pro 2':dict(img=BASE+'2026/12/real26-pixel-buds-pro-2.jpg',credit='Google press kit'),
# maker photo, permission not confirmed, chosen by Woo 2027-01-01; remove the same day if Sonos asks. Source: newsroom.sonos.com/en/assets/239412/
'Sonos Era 100 SL':dict(img=BASE+'2026/12/mk27-sonos-era-100-sl.jpg',credit='Sonos'),
'Bissell SpotClean Pro (3624)':_p('real26-tile-carpet.jpg','Bissell SpotClean Pro','Artoria2e5','Bissell_spot_clean_pro.jpg','by/3.0/','CC BY 3.0'),
'Amazon Echo Dot Max (2025)':_p('px26-echo-dot-max.jpg','Amazon Echo Dot Max','TaurusEmerald','Amazon_Echo_Dot_Max.jpg','by-sa/4.0/','CC BY-SA 4.0'),
'Kobo Libra Colour':_p('real26-kobo-libra-colour.jpg','Kobo Libra Colour','Kyu3a','Kobo_Libra_Colour.jpg','by-sa/4.0/','CC BY-SA 4.0'),
'Ninja CREAMi 7-in-1 (NC301)':_p('real26-ninja-creami.jpg','Ninja CREAMi','TaurusEmerald','Ninja_Creami_Ice_Cream_Maker.jpg','by-sa/4.0/','CC BY-SA 4.0'),
'Levoit Core 300-P air purifier':_p('real26-levoit-core-300.jpg','Levoit Core 300','Home Air Quality Guides','Air_Purifier_(Levoit_Core_300)_(49317752928).jpg','by-sa/2.0/','CC BY-SA 2.0'),
}
H='hqdefault'
VIDEO={
'Sony WF-1000XM6':('26UuyFQBOaU','hq1','Sony Europe'),'Anker Soundcore Liberty 4 NC':('Z3FvEPS5sfw','hqdefault','Anker soundcore'),
'TCL QM7L (55QM7L)':('sFSHIoy3iOo','hq2','The Display Guy'),'Roku Select Series (2026)':('9A0yIUbIt_M',H,'Dave Banter'),'LG C6 OLED (OLED55C6PUA)':('G_A5LsDxoHw','hq1','LG USA'),'Samsung S90H OLED (QN55S90HAEXZA)':('Whh_-qLwUuA',H,'Samsung'),'Sony Bravia 7 II (K55XR70M2)':('F5jQf549PPU',H,'Sony'),
'Kindle Paperwhite (2026, 16 GB)':('r5cWecDu_vQ','hq1','Good e-Reader'),'Kobo Clara BW':('-bPWRbrOzTk',H,'The eBook Reader'),'Kindle (2026, 6-inch)':('_P8Ey1lv8d8', 'hq3', 'Good e-Reader'),'Kindle Colorsoft (2026, 16 GB)':('H4WkFfIZxNU',H,'The eBook Reader'),
'TP-Link Tapo D225':('so4uHOxubnM', 'hq3', 'Eric Hernandez'),'eufy Video Doorbell E340':('OY09RhABNXM',H,'eufy'),'Aqara Doorbell Camera Hub G410':('Sg-sgHj4qc8',H,'Aqara'),'Reolink Video Doorbell PoE':('j5X2AOK0s2w',H,'Reolink'),'Ring Battery Doorbell 2K':('sFkrApiSHtw',H,'Ring'),
'eufy Omni S2':('0kZZWTQEO_I',H,'eufy'),'Roborock Qrevo Curv 2 Flow':('rk1HNKZwpvA',H,'Roborock Global'),'Dreame L50 Ultra':('cjryvaNYado', 'hq2', 'Vacuum Wars'),'Roborock Q7 M5+':('eAst0XqsP1o', 'hq1', 'SmartNest Tech'),
'Apple HomePod mini (2nd generation)':('xLL4UnrLNWs','hq2','Apple'),'Amazon Echo Studio (2025)':('4xL9bfMBT_8', 'hq3', 'Game N Box'),'Sonos Era 100':('8b0fuaPT9Kc',H,'Sonos'),
'Bissell Little Green 1400B':('gxueq3IVnt0','hq3','Vacuum Wars'),'Bissell Little Green Pet Pro (3909, or 3908 at Target)':('C_pMJxdjsjA',H,'BISSELL'),'Hoover CleanSlate Pet (FH14000V)':('CVUnlZvt94w','hq1','Hoover Canada'),
'TUSHY Classic 3.0':('mQ6pMBecxYw','hq3','CD Unboxing'),'KOHLER PureWash M300 seat':('kZGKijIQh64','hq2','KOHLER'),'TOTO Washlet S2 (electric)':('cOGpHzmH1qg',H,'BidetKing'),
'Ninja CREAMi XL (NC601)':('1TUcn0Il63c', 'hq2', 'Dean'),'Ninja CREAMi Scoop & Swirl (NC701)':('szZG_TAFkss',H,'Ninja Kitchen'),'Ninja CREAMi Deluxe (NC501)':('jtWMhR31V-I',H,'Just A Dad Approved'),
'ThermoWorks Thermapen NANO':('E9wzUa3ZzNo',H,'ThermoWorks'),'Lavatools Javelin PRO Duo':('yy-7nldwTLs', 'hq2', 'Everything Practical'),'TempPro (was ThermoPro) TP19H':('WVVh_MxATq8',H,'TempPro'),
'NOCO Boost XL GB50':('Z0t6CfYOXYE','hq2','NOCO'),'NOCO Boost HD GB70':('MmpUQ1Otv1M','hq2','NOCO'),'GOOLOO GP4000':('79woJzWMSEg', 'hq3', 'All4HimRacingVideos'),
'Apple AirTag 2 (4-pack)':('7tpeNjOyOvk',H,'Apple Support'),'O-Cedar EasyWring spin mop':('HQ7_jN2CGXc', 'hq1', 'JJ ASMR Unboxing'),'Rubbermaid Brilliance 10-piece set':('rwcm6P2CH38','hq3','Tesa Nicolanti'),'ChomChom Roller':('H5WwDAECcrU','hq3','ChomChomRoller'),'Carex Day-Light Classic Plus lamp':('peJdwqVVno4',H,'Carex'),
}
_T='2026/12/real26-tile-'
TILES={'wireless-earbuds':_T+'earbuds.jpg','tvs':_T+'tv.jpg','e-readers':_T+'ereader.jpg','video-doorbells':_T+'doorbell.jpg','robot-vacuums':_T+'robot.jpg','smart-speakers':_T+'speaker.jpg','carpet-cleaners':_T+'carpet.jpg','bidets':_T+'bidet.jpg','ice-cream-makers':_T+'creami.jpg','meat-thermometers':_T+'thermometer.jpg','jump-starters':_T+'jump.jpg'}
def _a(t,page,who,lic,ln): return f'<a href="{_C}{page}" target="_blank" rel="noopener">{t}</a> by {who} (<a href="{_L}{lic}" target="_blank" rel="noopener">{ln}</a>)'
TILECRED='; '.join([_a('AirPods Pro 3','Airpods_Modell_Pro_3.jpg','Burkhard Mücke','by-sa/4.0/','CC BY-SA 4.0'),_a('TV','Samsung_LED_TV.jpg','Kskhh','by-sa/4.0/','CC BY-SA 4.0'),_a('Kobo Libra Colour','Kobo_Libra_Colour.jpg','Kyu3a','by-sa/4.0/','CC BY-SA 4.0'),_a('Bissell SpotClean Pro','Bissell_spot_clean_pro.jpg','Artoria2e5','by/3.0/','CC BY 3.0'),_a('Ninja CREAMi','Ninja_Creami_Ice_Cream_Maker.jpg','TaurusEmerald','by-sa/4.0/','CC BY-SA 4.0'),_a('NOCO GB40','NOCO_Genius_Boost_GB40_-_Car_Battery_Booster_Jump_Starter_(27189494027).jpg','Tony Webster','by/2.0/','CC BY 2.0')])+'; Google, Roborock, LUXE Bidet and ThermoWorks press pictures. All cropped.'
def apply(items,pages):
    names={i['name'] for i in items}
    assert not (set(VIDEO)|set(PHOTO))-names,(set(VIDEO)|set(PHOTO))-names
    for i in items:
        i.pop('mk',None);i.pop('ty',None)
        if i['name'] in PHOTO: i.update(PHOTO[i['name']])
        elif i.get('img'): pass
        elif i['name'] in VIDEO: i['vd']=VIDEO[i['name']]
        else: print('text only:',i['name'])
    for p in pages: p['tim']=BASE+TILES[p['slug']] if p['slug'] in TILES else None
