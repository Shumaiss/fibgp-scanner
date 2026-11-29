"""
symbols.py — PSX universes for the scanner.

KSE100 below is a reasonably current constituent list; index composition is
rebalanced periodically (ticker changes applied Nov 2026: DAWH/ENGRO -> ENGROH,
SHEL -> WAFI; KSE100 matches the PSX
recomposition effective 1 Oct 2026; ALL_PSX matches the
PSX eligible-scrips list of 30 Nov 2026, ordinary shares, REITs and closed-end funds only,
minus symbols the free chart source has no data for), so the app exposes it as an editable text area and
can also pull the full live symbol directory from dps.psx.com.pk/symbols.
"""

# 95 of the 100 index members: BML, ENGROH, GAL, HUBC, TPLRF1 left out (no free data)
KSE100 = [
    "ABL", "ABOT", "AGP", "AHCL", "AICL", "AIRLINK", "AKBL", "APL", "ATLH",
    "ATRL", "BAFL", "BAHL", "BNWM", "BOP", "BWCL", "CHCC", "CNERGY", "COLG",
    "CPHL", "DCR", "DGKC", "EFERT", "FABL", "FATIMA", "FCCL", "FFC", "FFL",
    "FHAM", "GADT", "GHGL", "GHNI", "GLAXO", "HALEON", "HBL", "HCAR", "HGFA",
    "HINOON", "HMB", "IBFL", "ILP", "IMAGE", "INDU", "INIL", "ISL", "JDWS",
    "JVDC", "KAPCO", "KEL", "KOHC", "KTML", "LCI", "LOTCHEM", "LUCK", "MARI",
    "MCB", "MEBL", "MLCF", "MTL", "MUREB", "NATF", "NBP", "NCPL", "NESTLE",
    "NML", "NPL", "OGDC", "PAEL", "PAKT", "PGLC", "PIBTL", "PIOC", "PKGS",
    "POL", "POWER", "PPL", "PSEL", "PSO", "PSX", "PTC", "SAZEW", "SCBPL",
    "SEARL", "SHFA", "SNGP", "SRVI", "SSGC", "SSOM", "SYS", "TGL", "THALL",
    "THCCL", "TRG", "UBL", "UPFL", "YOUW",
]

# Compact liquid subset for quick scans
QUICK25 = [
    "HBL", "UBL", "MCB", "MEBL", "BAFL", "BAHL", "NBP", "BOP",
    "OGDC", "PPL", "POL", "MARI", "PSO", "SNGP", "SSGC", "APL",
    "FATIMA", "FFC", "EFERT", "LUCK", "DGKC", "MLCF", "SYS", "TRG",
    "KEL",
]


# Full PSX main-board universe (~435 tickers). Compiled statically
# because the live symbol directory (dps.psx.com.pk/symbols) blocks cloud
# hosts. Delisted / renamed symbols fail gracefully and are skipped. Missing
# ones can always be added via the Custom universe.
ALL_PSX = ['AABS', 'AAL', 'AATM', 'ABL', 'ABOT', 'ACPL', 'ADAMS', 'ADMM', 'AGHA', 'AGIC', 'AGIL', 'AGL', 'AGP', 'AGSML', 'AGTL', 'AHCL', 'AHL', 'AHTM', 'AICL', 'AIRLINK', 'AKBL', 'AKDHL', 'AKDSL', 'AKGL', 'ALAC', 'ALIFE', 'ALNRS', 'AMBL', 'AMTEX', 'ANL', 'ANSM', 'ANTM', 'APL', 'ARCTM', 'ARPAK', 'ARPL', 'ARUJ', 'ASC', 'ASHT', 'ASIC', 'ASL', 'ASTL', 'ASTM', 'ATBA', 'ATIL', 'ATLH', 'ATRL', 'AWTX', 'BAFL', 'BAFS', 'BAHL', 'BAPL', 'BATA', 'BCL', 'BECO', 'BELA', 'BERG', 'BFMOD', 'BGL', 'BHAT', 'BIFO', 'BIPL', 'BNWM', 'BOK', 'BOP', 'BPL', 'BTL', 'BUXL', 'BWCL', 'BWHL', 'CCM', 'CENI', 'CEPB', 'CFL', 'CHAS', 'CHBL', 'CHCC', 'CJPL', 'CLOV', 'CLVL', 'CNERGY', 'COLG', 'CPHL', 'CPPL', 'CRTM', 'CSAP', 'CSIL', 'CTM', 'DAAG', 'DADX', 'DBCI', 'DCL', 'DCR', 'DEL', 'DFML', 'DFSM', 'DGKC', 'DIIL', 'DINT', 'DLL', 'DMTM', 'DNCC', 'DOL', 'DSIL', 'DSL', 'DWAE', 'DWSM', 'DWTM', 'DYNO', 'ECOP', 'EFERT', 'EFUG', 'EFUL', 'ELCM', 'ELSM', 'EMCO', 'EPCL', 'EPQL', 'ESBL', 'EWIC', 'EXIDE', 'FABL', 'FANM', 'FASM', 'FATIMA', 'FCCL', 'FCEL', 'FCEPL', 'FCIBL', 'FCSC', 'FDPL', 'FECM', 'FECTC', 'FEM', 'FEROZ', 'FFC', 'FFL', 'FFLM', 'FHAM', 'FIBLM', 'FIL', 'FIMM', 'FLYNG', 'FML', 'FNEL', 'FPJM', 'FPRM', 'FRCL', 'FRSM', 'FSWL', 'FTMM', 'FTSM', 'FZCM', 'GADT', 'GAMON', 'GATI', 'GATM', 'GCIL', 'GEMPAPL', 'GFIL', 'GGGL', 'GGL', 'GHGL', 'GHNI', 'GIL', 'GLAXO', 'GOC', 'GRR', 'GRYL', 'GSPM', 'GTYR', 'GUSM', 'GVGL', 'GWLC', 'HABSM', 'HAEL', 'HAFL', 'HALEON', 'HASCOL', 'HBL', 'HCAR', 'HGFA', 'HICL', 'HIFA', 'HINO', 'HINOON', 'HIRAT', 'HMB', 'HPL', 'HRPL', 'HSPI', 'HTL', 'HUMNL', 'HUSI', 'HWQS', 'IBFL', 'IBLHL', 'ICCI', 'ICIBL', 'ICL', 'IDRT', 'IDYM', 'IGIHL', 'IGIL', 'ILP', 'IMAGE', 'IML', 'INDU', 'INIL', 'INKL', 'ISIL', 'ISL', 'ITTEFAQ', 'JATM', 'JDMT', 'JDWS', 'JGICL', 'JKSM', 'JLICL', 'JSBL', 'JSCL', 'JSGCL', 'JSIL', 'JSML', 'JUBS', 'JVDC', 'KAPCO', 'KCL', 'KEL', 'KHTC', 'KHYT', 'KML', 'KOHC', 'KOHE', 'KOHP', 'KOHTM', 'KOIL', 'KOSM', 'KPUS', 'KSBP', 'KSTM', 'KTML', 'LCI', 'LEUL', 'LOADS', 'LOTCHEM', 'LPGL', 'LPL', 'LSECL', 'LSEFSL', 'LUCK', 'MACFL', 'MACTER', 'MARI', 'MCB', 'MCBIM', 'MDTL', 'MEBL', 'MEHT', 'MERIT', 'MFFL', 'MFL', 'MIRKS', 'MLCF', 'MQTM', 'MRNS', 'MSCL', 'MSOT', 'MTL', 'MUGHAL', 'MUREB', 'MWMP', 'NAGC', 'NATF', 'NATM', 'NBP', 'NCL', 'NCML', 'NCPL', 'NESTLE', 'NETSOL', 'NEXT', 'NICL', 'NML', 'NONS', 'NPL', 'NRL', 'NRSL', 'NSRM', 'OBOY', 'OCTOPUS', 'OGDC', 'OLPL', 'OLPM', 'OML', 'ORM', 'OTSU', 'PABC', 'PACE', 'PAEL', 'PAKD', 'PAKL', 'PAKOXY', 'PAKRI', 'PAKT', 'PASL', 'PASM', 'PCAL', 'PECO', 'PGLC', 'PHDL', 'PIAHCLA', 'PIAHCLB', 'PIBTL', 'PICT', 'PIL', 'PIM', 'PINL', 'PIOC', 'PKGI', 'PKGP', 'PKGS', 'PMRS', 'PNSC', 'POL', 'POML', 'POWER', 'PPL', 'PPP', 'PPVC', 'PREMA', 'PRET', 'PRL', 'PRWM', 'PSEL', 'PSO', 'PSX', 'PSYL', 'PTC', 'PTL', 'QUET', 'QUICE', 'REDCO', 'REWM', 'RICL', 'RMPL', 'RPL', 'RUBY', 'RUPL', 'SAIF', 'SANE', 'SANSM', 'SAPT', 'SARC', 'SASML', 'SAZEW', 'SBL', 'SCBPL', 'SEARL', 'SEL', 'SEPL', 'SERT', 'SFL', 'SGABL', 'SGF', 'SHCM', 'SHDT', 'SHEZ', 'SHFA', 'SHJS', 'SHNI', 'SHSML', 'SIBL', 'SIEM', 'SINDM', 'SITC', 'SKRS', 'SLL', 'SLYT', 'SMCPL', 'SML', 'SNAI', 'SNBL', 'SNGP', 'SPEL', 'SPL', 'SPWL', 'SRVI', 'SSGC', 'SSML', 'SSOM', 'STCL', 'STJT', 'STML', 'STPL', 'STYLERS', 'SUHJ', 'SURC', 'SUTM', 'SYM', 'SYS', 'SZTM', 'TATM', 'TCORP', 'TELE', 'TGL', 'THALL', 'THCCL', 'TICL', 'TOMCL', 'TOWL', 'TPL', 'TPLP', 'TPLT', 'TREET', 'TRG', 'TRIPF', 'TRSM', 'TSBL', 'TSMF', 'TSML', 'TSPL', 'UBDL', 'UBL', 'UCAPM', 'UDLI', 'UDPL', 'UNIC', 'UNITY', 'UPFL', 'UVIC', 'WAHN', 'WAVES', 'WAVESAPP', 'WTL', 'YOUW', 'ZAHID', 'ZIL', 'ZTL']
