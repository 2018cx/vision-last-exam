#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
# Recorded register entries, independently checked in authoring/check_source.py.
cat > "$workspace/answer.json" <<'ORACLE'
{
  "A01": [
    "representant",
    "18374"
  ],
  "A02": [
    "bonne",
    "21399"
  ],
  "A04": [
    "gouvernante",
    "21399"
  ],
  "A05": [
    "gondemagasin",
    "16352"
  ],
  "A07": [
    "ebeniste",
    "11158"
  ],
  "A08": [
    "hoteliere",
    "18371"
  ],
  "A10": [
    "femmedechambre",
    "21399"
  ],
  "A11": [
    "gondhotel",
    "18373"
  ],
  "A13": [
    "ajusteur",
    "12211"
  ],
  "A15": [
    "gondhotel",
    "18371"
  ],
  "A16": [
    "fddappareilsdeclairage",
    "12260"
  ],
  "A19": [
    "palfrenier",
    "17353"
  ],
  "A20": [
    "femmedemenage",
    "21399"
  ],
  "A22": [
    "entrepreneur",
    "14325"
  ],
  "A25": [
    "camionneur",
    "17353"
  ],
  "A27": [
    "commis",
    "18377"
  ],
  "A29": [
    "commissionnaire",
    "18374"
  ],
  "B02": [
    "industriel",
    "22408"
  ],
  "B09": [
    "employe",
    "18377"
  ],
  "B11": [
    "electricien",
    "12265"
  ],
  "B14": [
    "piqueur",
    "10148"
  ],
  "B17": [
    "employe",
    "18377"
  ],
  "B19": [
    "marchande",
    "18374"
  ],
  "B20": [
    "mecanicien",
    "12260"
  ],
  "B26": [
    "peintre",
    "16331"
  ],
  "B27": [
    "menagere",
    "21399"
  ],
  "B28": [
    "electricien",
    "12265"
  ],
  "B30": [
    "journaliere",
    "16352"
  ],
  "C02": [
    "pgrainetier",
    "18374"
  ],
  "C03": [
    "d",
    "18374"
  ],
  "C05": [
    "concierge",
    "21399"
  ],
  "C09": [
    "ecaissier",
    "18375"
  ],
  "C10": [
    "employee",
    "18377"
  ],
  "C11": [
    "commercant",
    "18374"
  ],
  "C12": [
    "sp",
    "18374"
  ],
  "C13": [
    "domest",
    "21399"
  ],
  "C14": [
    "negttissus",
    "18374"
  ],
  "C15": [
    "sp",
    "18374"
  ],
  "C16": [
    "artiste",
    "19388"
  ],
  "C17": [
    "sp",
    "22408"
  ],
  "C18": [
    "partisan",
    "18374"
  ],
  "C19": [
    "sp",
    "18374"
  ],
  "C20": [
    "comptable",
    "18375"
  ],
  "C22": [
    "ebureau",
    "18377"
  ],
  "C23": [
    "caissiercomp",
    "18375"
  ],
  "C24": [
    "edactylo",
    "18376"
  ],
  "C25": [
    "ebanque",
    "18377"
  ],
  "C26": [
    "d",
    "18377"
  ],
  "C27": [
    "sp",
    "22408"
  ],
  "C29": [
    "mecanicien",
    "12260"
  ],
  "D01": [
    "ebanque",
    "18377"
  ],
  "D02": [
    "sp",
    "18377"
  ],
  "D04": [
    "chauffeur",
    "17356"
  ],
  "D05": [
    "sp",
    "17356"
  ],
  "D06": [
    "ebanque",
    "18377"
  ],
  "D07": [
    "sp",
    "22408"
  ],
  "D09": [
    "fdemenage",
    "21399"
  ],
  "D10": [
    "ecomce",
    "18377"
  ],
  "D11": [
    "pmdcafevins",
    "18371"
  ],
  "D12": [
    "d",
    "18371"
  ],
  "D14": [
    "photelier",
    "18371"
  ],
  "D15": [
    "d",
    "18371"
  ],
  "D16": [
    "valetchambre",
    "21399"
  ],
  "D17": [
    "femmedechambre",
    "21399"
  ],
  "D20": [
    "sp",
    "22408"
  ],
  "D21": [
    "aviateur",
    "12304"
  ],
  "D22": [
    "aviatrice",
    "12304"
  ],
  "D23": [
    "ecomptable",
    "18375"
  ],
  "D24": [
    "sp",
    "22408"
  ],
  "D25": [
    "journaliste",
    "19389"
  ],
  "D26": [
    "sp",
    "19389"
  ],
  "D27": [
    "representant",
    "18374"
  ],
  "D28": [
    "ingenieur",
    "12174"
  ],
  "D29": [
    "fabtmaroquinerie",
    "10157"
  ],
  "D30": [
    "edecommce",
    "18377"
  ],
  "E05": [
    "eedebeau",
    "18377"
  ],
  "E11": [
    "eeaugaz",
    "18377"
  ],
  "E14": [
    "camionneur",
    "17353"
  ],
  "E21": [
    "peintre",
    "14331"
  ],
  "E24": [
    "concierge",
    "21399"
  ],
  "E27": [
    "stenodactyl",
    "18376"
  ],
  "E28": [
    "eehotel",
    "18373"
  ],
  "F03": [
    "edecce",
    "18377"
  ],
  "F12": [
    "chauffeur",
    "12307"
  ],
  "F22": [
    "journalier",
    "16352"
  ],
  "F23": [
    "journalier",
    "16352"
  ],
  "F24": [
    "menuisier",
    "11159"
  ],
  "G01": [
    "journaliere",
    "16352"
  ],
  "G02": [
    "menagere",
    "21399"
  ],
  "G03": [
    "manoeuvre",
    "16352"
  ],
  "G05": [
    "oajusteur",
    "12211"
  ],
  "G06": [
    "omonteur",
    "12237"
  ],
  "G08": [
    "manutent",
    "16352"
  ],
  "G11": [
    "journalier",
    "16352"
  ],
  "G12": [
    "omonteur",
    "12237"
  ],
  "G14": [
    "gardien",
    "21399"
  ],
  "G15": [
    "journaliere",
    "16352"
  ],
  "G17": [
    "journalier",
    "16352"
  ],
  "G19": [
    "manoeuvre",
    "16352"
  ],
  "G20": [
    "telegraphiste",
    "22402"
  ],
  "G22": [
    "journaliere",
    "16352"
  ],
  "G24": [
    "journalier",
    "16352"
  ],
  "G26": [
    "onickeleur",
    "12239"
  ],
  "G30": [
    "manoeuvre",
    "16352"
  ],
  "H01": [
    "ebureau",
    "18377"
  ],
  "H05": [
    "ocoiffeur",
    "20390"
  ],
  "H06": [
    "journaliere",
    "16352"
  ],
  "H08": [
    "journalier",
    "16352"
  ],
  "H09": [
    "manoeuvre",
    "16352"
  ],
  "H10": [
    "debardeur",
    "16352"
  ],
  "H11": [
    "menagere",
    "21399"
  ],
  "H13": [
    "journalier",
    "16352"
  ],
  "H14": [
    "menagere",
    "21399"
  ],
  "H18": [
    "coltineur",
    "16352"
  ],
  "H19": [
    "ocharbonnier",
    "18374"
  ],
  "H20": [
    "omenuisier",
    "11159"
  ],
  "H23": [
    "omarechalft",
    "12235"
  ],
  "H25": [
    "manoeuvre",
    "16352"
  ],
  "H26": [
    "journaliere",
    "16352"
  ],
  "H29": [
    "journalier",
    "16352"
  ],
  "H30": [
    "menagere",
    "21399"
  ],
  "I11": [
    "edessinat",
    "14322"
  ],
  "I16": [
    "einfirmie",
    "20392"
  ],
  "I17": [
    "edactylo",
    "18376"
  ],
  "I18": [
    "edacty",
    "18376"
  ],
  "I19": [
    "d",
    "18376"
  ],
  "I20": [
    "einstitce",
    "19385"
  ],
  "I21": [
    "edacty",
    "18376"
  ],
  "I22": [
    "d",
    "18376"
  ],
  "I29": [
    "empbanq",
    "18377"
  ],
  "J01": [
    "d",
    "21399"
  ],
  "J07": [
    "econcierge",
    "21399"
  ],
  "K02": [
    "peintbat",
    "14331"
  ],
  "K08": [
    "concierge",
    "21399"
  ],
  "L03": [
    "gonmagas",
    "16352"
  ],
  "L12": [
    "quincaillier",
    "18374"
  ],
  "L20": [
    "bimbelotier",
    "11161"
  ],
  "L26": [
    "cuisinier",
    "18372"
  ],
  "M02": [
    "photelier",
    "18371"
  ],
  "M03": [
    "d",
    "18371"
  ],
  "M06": [
    "eingenieur",
    "12174"
  ],
  "M07": [
    "goncafe",
    "18373"
  ],
  "M09": [
    "ofourreur",
    "10152"
  ],
  "M11": [
    "eingenieur",
    "12174"
  ],
  "M17": [
    "reprtdec",
    "18374"
  ],
  "M19": [
    "ofourreur",
    "10152"
  ],
  "M20": [
    "edece",
    "18377"
  ],
  "M21": [
    "ocuisinier",
    "12372"
  ],
  "M25": [
    "edecce",
    "18377"
  ],
  "M27": [
    "eingenieur",
    "13174"
  ],
  "M28": [
    "comptable",
    "18375"
  ],
  "M29": [
    "etudiant",
    "19389"
  ],
  "N01": [
    "edece",
    "18377"
  ],
  "N02": [
    "otourneur",
    "12254"
  ],
  "N04": [
    "ebureau",
    "18377"
  ],
  "N05": [
    "emagasinier",
    "16351"
  ],
  "N06": [
    "concierge",
    "21399"
  ],
  "N07": [
    "omecien",
    "12260"
  ],
  "N15": [
    "d",
    "16352"
  ],
  "N23": [
    "oajusteur",
    "12211"
  ],
  "N25": [
    "mdtissus",
    "18374"
  ],
  "O02": [
    "neant",
    "12260"
  ],
  "O03": [
    "pharmacien",
    "19384"
  ],
  "O04": [
    "neant",
    "19384"
  ],
  "O06": [
    "neant",
    "22108"
  ],
  "O07": [
    "rtcce",
    "18374"
  ],
  "O08": [
    "neant",
    "18374"
  ],
  "O15": [
    "rtcce",
    "18374"
  ],
  "O16": [
    "neant",
    "18374"
  ],
  "O20": [
    "omachiniste",
    "12222"
  ],
  "O21": [
    "neant",
    "12222"
  ],
  "O23": [
    "ingenieur",
    "12174"
  ],
  "O24": [
    "ebanque",
    "18377"
  ],
  "O27": [
    "rept",
    "18374"
  ],
  "O28": [
    "infirmiere",
    "20392"
  ],
  "O29": [
    "mecdent",
    "20395"
  ],
  "O30": [
    "edeb",
    "18377"
  ],
  "P02": [
    "comcuis",
    "18374"
  ],
  "P03": [
    "edactylo",
    "18376"
  ],
  "P06": [
    "elevebarts",
    "19389"
  ],
  "P09": [
    "ecce",
    "18377"
  ],
  "P11": [
    "neant",
    "22408"
  ],
  "P16": [
    "neant",
    "12265"
  ],
  "P17": [
    "d",
    "21399"
  ],
  "P18": [
    "ingenieur",
    "12174"
  ],
  "P19": [
    "neant",
    "12174"
  ],
  "P23": [
    "neant",
    "18374"
  ],
  "P24": [
    "rept",
    "18374"
  ],
  "P25": [
    "d",
    "21399"
  ],
  "P26": [
    "entrepreneur",
    "22408"
  ],
  "P29": [
    "d",
    "21399"
  ],
  "P30": [
    "restt",
    "18371"
  ]
}
ORACLE
