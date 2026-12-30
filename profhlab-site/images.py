"""Product pictures added 2026-12-30. name -> (slug, type) for made pictures; REAL overrides with a licensed photo.
Files live in the profhlab.com media library as px26-<slug>.jpg. Made pictures are generic and labeled as illustrations."""
BASE='https://profhlab.com/wp-content/uploads/2026/12/px26-'
MADE={
'TCL QM7L (55QM7L)':('tcl-qm7l','TV'),'Roku Select Series (2026)':('roku-select','TV'),'LG C6 OLED (OLED55C6PUA)':('lg-c6','OLED TV'),'Samsung S90H OLED (QN55S90HAEXZA)':('samsung-s90h','OLED TV'),'Sony Bravia 7 II (K55XR70M2)':('sony-bravia7','TV'),
'Kindle Paperwhite (2026, 16 GB)':('kindle-paperwhite','e-reader'),'Kobo Clara BW':('kobo-clara-bw','e-reader'),'Kindle (2026, 6-inch)':('kindle','e-reader'),'Kindle Colorsoft (2026, 16 GB)':('kindle-colorsoft','color e-reader'),'Kobo Libra Colour':('kobo-libra-colour-v2','color e-reader'),
'TP-Link Tapo D225':('tapo-d225','video doorbell'),'eufy Video Doorbell E340':('eufy-e340','video doorbell'),'Aqara Doorbell Camera Hub G410':('aqara-g410','video doorbell'),'Reolink Video Doorbell PoE':('reolink-poe','video doorbell'),'Ring Battery Doorbell 2K':('ring-battery-2k','video doorbell'),
'eufy Omni S2':('eufy-omni-s2','robot vacuum'),'Roborock Qrevo Curv 2 Flow':('curv-2-flow','robot vacuum'),'Dreame L50 Ultra':('dreame-l50','robot vacuum'),'Roborock Q7 M5+':('q7-m5','robot vacuum'),
'Sonos Era 100 SL':('sonos-era-100-sl','speaker'),'Apple HomePod mini (2nd generation)':('homepod-mini-2','smart speaker'),'Amazon Echo Dot Max (2025)':('echo-dot-max','smart speaker'),'Amazon Echo Studio (2025)':('echo-studio','smart speaker'),'Sonos Era 100':('sonos-era-100','smart speaker'),
'Bissell Little Green 1400B':('little-green','carpet spot cleaner'),'Bissell Little Green Pet Pro (3909, or 3908 at Target)':('little-green-pet-pro','carpet spot cleaner'),'Bissell SpotClean Pro (3624)':('spotclean-pro','carpet spot cleaner'),'Hoover CleanSlate Pet (FH14000V)':('cleanslate','carpet spot cleaner'),
'TUSHY Classic 3.0':('tushy-classic','bidet attachment'),'KOHLER PureWash M300 seat':('kohler-m300','bidet seat'),'TOTO Washlet S2 (electric)':('toto-s2','electric bidet seat'),
'Ninja CREAMi 7-in-1 (NC301)':('creami-7-in-1','frozen dessert machine'),'Ninja CREAMi XL (NC601)':('creami-xl','frozen dessert machine'),'Ninja CREAMi Scoop & Swirl (NC701)':('scoop-swirl','soft-serve machine'),'Ninja CREAMi Deluxe (NC501)':('creami-deluxe','frozen dessert machine'),
'ThermoWorks Thermapen NANO':('thermapen-nano','meat thermometer'),'Lavatools Javelin PRO Duo':('javelin-pro-duo','meat thermometer'),'TempPro (was ThermoPro) TP19H':('tp19h','meat thermometer'),
'NOCO Boost XL GB50':('gb50','jump starter'),'NOCO Boost HD GB70':('gb70','jump starter'),'GOOLOO GP4000':('gp4000','jump starter'),
'Apple AirTag 2 (4-pack)':('airtag','set of trackers'),'Levoit Core 300-P air purifier':('levoit-300','air purifier'),'O-Cedar EasyWring spin mop':('spin-mop','spin mop'),'Rubbermaid Brilliance 10-piece set':('brilliance','set of food containers'),'ChomChom Roller':('chomchom','pet hair roller'),'Carex Day-Light Classic Plus lamp':('carex','light therapy lamp'),
}
REAL={'Amazon Echo Dot Max (2025)':dict(img=BASE+'echo-dot-max.jpg',ph='Amazon Echo Dot Max',credit='TaurusEmerald',src='https://commons.wikimedia.org/wiki/File:Amazon_Echo_Dot_Max.jpg',lic='https://creativecommons.org/licenses/by-sa/4.0/',licname='CC BY-SA 4.0')}  # name -> dict(img=<full URL>,credit=,src=,lic=,licname=,ph=)
TILES={'tvs':'tcl-qm7l','e-readers':'kindle-paperwhite','video-doorbells':'eufy-e340','robot-vacuums':'curv-2-flow','smart-speakers':'homepod-mini-2','carpet-cleaners':'little-green','bidets':'kohler-m300','ice-cream-makers':'creami-7-in-1','meat-thermometers':'thermapen-nano','jump-starters':'gb50'}
VER=''
def apply(items,pages):
    names={i['name'] for i in items}
    assert not set(MADE)-names,set(MADE)-names
    for i in items:
        if i.get('img') and not i['img'].startswith('http'): continue
        if i['name'] in REAL: i.update(REAL[i['name']]); i.pop('mk',None)
        else:
            s,t=MADE[i['name']]; i['mk']=BASE+s+VER+'.jpg'; i['ty']=t
    for p in pages: p['tim']=BASE+TILES[p['slug']]+VER+'.jpg'
