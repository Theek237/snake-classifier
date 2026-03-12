"""
rebuild_labelmap.py
Rebuilds label_map.json from scratch using the known
class_id → species mapping from the Kaggle dataset CSV.

Usage: python rebuild_labelmap.py
"""

import json
from pathlib import Path

BASE_DIR = Path(__file__).parent

# Full mapping from the dataset CSV
# Format: class_id → (binomial_name, is_poisonous)
SPECIES_DATA = {
    "18":  ("Agkistrodon contortrix",        True),
    "20":  ("Agkistrodon piscivorus",         True),
    "25":  ("Ahaetulla nasuta",               False),
    "26":  ("Ahaetulla prasina",              False),
    "52":  ("Austrelaps superbus",            True),
    "57":  ("Bitis arietans",                 True),
    "60":  ("Boa constrictor",                False),
    "73":  ("Boiga kraepelini",               False),
    "83":  ("Bothriechis schlegelii",         True),
    "87":  ("Bothrops asper",                 True),
    "88":  ("Bothrops atrox",                 True),
    "95":  ("Bungarus caeruleus",             True),
    "96":  ("Bungarus fasciatus",             True),
    "97":  ("Bungarus multicinctus",          True),
    "110": ("Causus rhombeatus",              True),
    "111": ("Cemophora coccinea",             False),
    "113": ("Cerberus rynchops",              False),
    "114": ("Cerastes cerastes",              True),
    "122": ("Chrysopelea ornata",             False),
    "124": ("Coluber constrictor",            False),
    "135": ("Coronella austriaca",            False),
    "140": ("Crotalus atrox",                 True),
    "141": ("Crotalus durissus",              True),
    "142": ("Crotalus horridus",              True),
    "143": ("Crotalus molossus",              True),
    "144": ("Crotalus ruber",                 True),
    "145": ("Crotalus scutulatus",            True),
    "146": ("Crotalus viridis",               True),
    "155": ("Daboia russelii",                True),
    "158": ("Dendroaspis angusticeps",        True),
    "159": ("Dendroaspis jamesoni",           True),
    "162": ("Dendroaspis polylepis",          True),
    "163": ("Dendroaspis viridis",            True),
    "172": ("Dispholidus typus",              True),
    "175": ("Drymarchon corais",              False),
    "178": ("Drymobius margaritiferus",       False),
    "191": ("Echis carinatus",                True),
    "193": ("Echis ocellatus",                True),
    "198": ("Elaphe carinata",                False),
    "199": ("Elaphe climacophora",            False),
    "202": ("Elaphe obsoleta",                False),
    "203": ("Elaphe quatuorlineata",          False),
    "204": ("Elaphe radiata",                 False),
    "206": ("Elaphe taeniura",                False),
    "210": ("Epicrates cenchria",             False),
    "215": ("Eunectes murinus",               False),
    "220": ("Farancia abacura",               False),
    "221": ("Farancia erytrogramma",          False),
    "224": ("Gonyosoma oxycephalum",          False),
    "228": ("Helicops leopardinus",           False),
    "240": ("Heterodon nasicus",              False),
    "241": ("Heterodon platirhinos",          False),
    "255": ("Hydrophis cyanocinctus",         True),
    "258": ("Hydrophis platurus",             True),
    "270": ("Imantodes cenchoa",              False),
    "280": ("Lampropeltis californiae",       False),
    "281": ("Lampropeltis getula",            False),
    "282": ("Lampropeltis triangulum",        False),
    "284": ("Lampropeltis zonata",            False),
    "287": ("Langaha madagascariensis",       False),
    "291": ("Laticauda colubrina",            True),
    "293": ("Laticauda semifasciata",         True),
    "297": ("Leptodeira septentrionalis",     False),
    "300": ("Leptophis ahaetulla",            False),
    "305": ("Lichanura trivirgata",           False),
    "307": ("Liochlorophis vernalis",         False),
    "309": ("Liophis poecilogyrus",           False),
    "315": ("Lycodon aulicus",                False),
    "319": ("Lycodon capucinus",              False),
    "321": ("Lycodon effraenis",              False),
    "335": ("Masticophis flagellum",          False),
    "338": ("Masticophis lateralis",          False),
    "340": ("Micrurus fulvius",               True),
    "341": ("Micrurus lemniscatus",           True),
    "342": ("Micrurus nigrocinctus",          True),
    "344": ("Morelia spilota",                False),
    "345": ("Morelia viridis",                False),
    "347": ("Naja atra",                      True),
    "348": ("Naja kaouthia",                  True),
    "349": ("Naja mossambica",                True),
    "350": ("Naja naja",                      True),
    "351": ("Naja nigricollis",               True),
    "352": ("Naja oxiana",                    True),
    "353": ("Naja philippinensis",            True),
    "354": ("Naja samarensis",                True),
    "355": ("Naja siamensis",                 True),
    "356": ("Naja sputatrix",                 True),
    "357": ("Nerodia fasciata",               False),
    "358": ("Nerodia rhombifer",              False),
    "359": ("Nerodia sipedon",                False),
    "363": ("Notechis scutatus",              True),
    "366": ("Oligodon formosanus",            False),
    "371": ("Ophiophagus hannah",             True),
    "374": ("Oxybelis aeneus",                False),
    "376": ("Oxyuranus microlepidotus",       True),
    "377": ("Oxyuranus scutellatus",          True),
    "381": ("Pantherophis guttatus",          False),
    "382": ("Pantherophis obsoletus",         False),
    "383": ("Pantherophis spiloides",         False),
    "386": ("Pelamis platura",                True),
    "391": ("Philodryas olfersii",            False),
    "399": ("Pituophis catenifer",            False),
    "400": ("Pituophis melanoleucus",         False),
    "403": ("Platyceps najadum",              False),
    "408": ("Pseudechis australis",           True),
    "409": ("Pseudechis porphyriacus",        True),
    "411": ("Pseudonaja textilis",            True),
    "413": ("Python bivittatus",              False),
    "414": ("Python molurus",                 False),
    "415": ("Python regius",                  False),
    "416": ("Python reticulatus",             False),
    "417": ("Python sebae",                   False),
    "420": ("Regina septemvittata",           False),
    "424": ("Rhabdophis tigrinus",            True),
    "430": ("Rhinocheilus lecontei",          False),
    "435": ("Sibon nebulatus",                False),
    "437": ("Sistrurus catenatus",            True),
    "438": ("Sistrurus miliarius",            True),
    "440": ("Spalerosophis diadema",          False),
    "445": ("Spilotes pullatus",              False),
    "449": ("Storeria dekayi",                False),
    "450": ("Storeria occipitomaculata",      False),
    "457": ("Tantilla coronata",              False),
    "460": ("Thamnophis elegans",             False),
    "461": ("Thamnophis marcianus",           False),
    "462": ("Thamnophis proximus",            False),
    "463": ("Thamnophis radix",               False),
    "464": ("Thamnophis sauritus",            False),
    "465": ("Thamnophis sirtalis",            False),
    "470": ("Tiliqua scincoides",             False),
    "476": ("Trimorphodon biscutatus",        False),
    "480": ("Tropidoclonion lineatum",        False),
    "483": ("Tropidolaemus wagleri",          True),
    "490": ("Vipera ammodytes",               True),
    "491": ("Vipera aspis",                   True),
    "492": ("Vipera berus",                   True),
    "493": ("Vipera latastei",                True),
    "494": ("Vipera ursinii",                 True),
    "497": ("Virginia striatula",             False),
    "499": ("Virginia valeriae",              False),
    "544": ("Xenodon rabdocephalus",          False),
    "578": ("Boiga dendrophila",              False),
    "618": ("Natrix natrix",                  False),
    "641": ("Natrix tessellata",              False),
    "691": ("Ptyas mucosa",                   False),
    "710": ("Coelognathus radiatus",          False),
    "746": ("Vipera xanthina",                True),
    "751": ("Xenochrophis piscator",          False),
}


def rebuild():
    # Sort keys numerically — same order Keras uses
    sorted_keys = sorted(SPECIES_DATA.keys(), key=lambda x: int(x))

    label_map = {}
    for idx, class_id in enumerate(sorted_keys):
        binomial, poisonous = SPECIES_DATA[class_id]
        label_map[class_id] = {
            "label_id": idx,
            "binomial":  binomial,
            "poisonous": poisonous,
        }

    # Save
    out_path = BASE_DIR / "label_map.json"
    with open(out_path, "w") as f:
        json.dump(label_map, f, indent=2)

    print(f"✅ label_map.json rebuilt — {len(label_map)} classes")
    print("\nFirst 5 entries:")
    for k, v in list(label_map.items())[:5]:
        poison = "☠️ " if v["poisonous"] else "✅"
        print(f"  {k} → {v['binomial']:<35} {poison}")

    print("\nVerifying class 462 (your test prediction):")
    if "462" in label_map:
        print(f"  462 → {label_map['462']}")


if __name__ == "__main__":
    rebuild()