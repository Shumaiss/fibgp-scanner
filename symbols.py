"""
symbols.py — PSX universes for the scanner.

KSE100 below is a reasonably current constituent list; index composition is
rebalanced periodically (ticker changes applied Nov 2026: DAWH/ENGRO -> ENGROH,
SHEL -> WAFI; KSE100 matches the PSX
recomposition effective 1 Oct 2026; ALL_PSX matches the
PSX eligible-scrips list of 30 Nov 2026, ordinary shares, REITs and closed-end funds only), so the app exposes it as an editable text area and
can also pull the full live symbol directory from dps.psx.com.pk/symbols.
"""

KSE100 = [
    "ABL", "ABOT", "AGP", "AHCL", "AICL", "AIRLINK", "AKBL", "APL", "ATLH",
    "ATRL", "BAFL", "BAHL", "BML", "BNWM", "BOP", "BWCL", "CHCC", "CNERGY",
    "COLG", "CPHL", "DCR", "DGKC", "EFERT", "ENGROH", "FABL", "FATIMA", "FCCL",
    "FFC", "FFL", "FHAM", "GADT", "GAL", "GHGL", "GHNI", "GLAXO", "HALEON",
    "HBL", "HCAR", "HGFA", "HINOON", "HMB", "HUBC", "IBFL", "ILP", "IMAGE",
    "INDU", "INIL", "ISL", "JDWS", "JVDC", "KAPCO", "KEL", "KOHC", "KTML",
    "LCI", "LOTCHEM", "LUCK", "MARI", "MCB", "MEBL", "MLCF", "MTL", "MUREB",
    "NATF", "NBP", "NCPL", "NESTLE", "NML", "NPL", "OGDC", "PAEL", "PAKT",
    "PGLC", "PIBTL", "PIOC", "PKGS", "POL", "POWER", "PPL", "PSEL", "PSO",
    "PSX", "PTC", "SAZEW", "SCBPL", "SEARL", "SHFA", "SNGP", "SRVI", "SSGC",
    "SSOM", "SYS", "TGL", "THALL", "THCCL", "TPLRF1", "TRG", "UBL", "UPFL",
    "YOUW",
]

# Compact liquid subset for quick scans
QUICK25 = [
    "HBL", "UBL", "MCB", "MEBL", "BAFL", "BAHL", "NBP", "BOP", "OGDC",
    "PPL", "POL", "MARI", "PSO", "SNGP", "SSGC", "WAFI", "ENGROH", "FFC",
    "EFERT", "LUCK", "DGKC", "MLCF", "SYS", "TRG", "HUBC",
]


# Full PSX main-board universe (~435 tickers). Compiled statically
# because the live symbol directory (dps.psx.com.pk/symbols) blocks cloud
# hosts. Delisted / renamed symbols fail gracefully and are skipped. Missing
# ones can always be added via the Custom universe.
ALL_PSX = ['AABS', 'AAL', 'AASM', 'AATM', 'ABHI', 'ABL', 'ABOT', 'ABSON', 'ACPL', 'ADAMS', 'ADMM', 'AGHA', 'AGIC', 'AGIL', 'AGL', 'AGP', 'AGSML', 'AGTL', 'AHCL', 'AHL', 'AHTM', 'AICL', 'AIRLINK', 'AKBL', 'AKDHL', 'AKDSL', 'AKGL', 'ALAC', 'ALIFE', 'ALNRS', 'ALTN', 'AMBL', 'AMSL', 'AMTEX', 'ANL', 'ANNT', 'ANSM', 'ANTM', 'APL', 'APOT', 'ARCTM', 'ARMG', 'ARPAK', 'ARPL', 'ARUJ', 'ASC', 'ASHT', 'ASIC', 'ASL', 'ASTL', 'ASTM', 'ATBA', 'ATIL', 'ATLH', 'ATRL', 'AVN', 'AWTX', 'AZMT', 'BAFL', 'BAFS', 'BAHL', 'BAPL', 'BATA', 'BBFL', 'BCL', 'BECO', 'BELA', 'BERG', 'BFAGRO', 'BFBIO', 'BFMOD', 'BGL', 'BHAT', 'BIFO', 'BIIC', 'BIPL', 'BLUEX', 'BML', 'BNL', 'BNWM', 'BOK', 'BOP', 'BPL', 'BRRG', 'BTL', 'BUXL', 'BWCL', 'BWHL', 'CCM', 'CENI', 'CEPB', 'CFL', 'CHAS', 'CHBL', 'CHCC', 'CJPL', 'CLOV', 'CLVL', 'CNERGY', 'COLG', 'CPHL', 'CPPL', 'CRTM', 'CSAP', 'CSIL', 'CTM', 'CWHC', 'DAAG', 'DADX', 'DBCI', 'DBSL', 'DCL', 'DCR', 'DCTL', 'DEL', 'DFML', 'DFSM', 'DGKC', 'DIIL', 'DINT', 'DKTM', 'DLL', 'DMC', 'DMTM', 'DNCC', 'DOL', 'DSFL', 'DSIL', 'DSL', 'DWAE', 'DWSM', 'DWTM', 'DYNO', 'ECOP', 'EFERT', 'EFUG', 'EFUL', 'ELCM', 'ELSM', 'EMCO', 'ENGL', 'ENGROH', 'EPCL', 'EPQL', 'ESBL', 'EWIC', 'EXIDE', 'FABL', 'FAEL', 'FANM', 'FASM', 'FATIMA', 'FCCL', 'FCEL', 'FCEPL', 'FCIBL', 'FCL', 'FCONM', 'FCSC', 'FDPL', 'FECM', 'FECTC', 'FEM', 'FEROZ', 'FFC', 'FFL', 'FFLM', 'FHAM', 'FIBLM', 'FIL', 'FIM', 'FIMM', 'FLYNG', 'FML', 'FNBM', 'FNEL', 'FPJM', 'FPRM', 'FRCL', 'FRSM', 'FSWL', 'FTHM', 'FTMM', 'FTSM', 'FZCM', 'GADT', 'GAL', 'GAMON', 'GATI', 'GATM', 'GCIL', 'GCWL', 'GDL', 'GEMBCEM', 'GEMMEL', 'GEMNETS', 'GEMPACRA', 'GEMPAPL', 'GFIL', 'GGGL', 'GGL', 'GHGL', 'GHNI', 'GIL', 'GLAXO', 'GLOT', 'GOC', 'GRR', 'GRYL', 'GSPM', 'GTYR', 'GUSM', 'GUTM', 'GVGL', 'GWLC', 'HABSM', 'HADC', 'HAEL', 'HAFL', 'HAJT', 'HALEON', 'HASCOL', 'HATM', 'HBL', 'HCAR', 'HGFA', 'HICL', 'HIFA', 'HINO', 'HINOON', 'HIRAT', 'HKKT', 'HMB', 'HMIM', 'HPL', 'HRPL', 'HSPI', 'HTL', 'HUBC', 'HUMNL', 'HUSI', 'HWQS', 'IBFL', 'IBLHL', 'ICCI', 'ICIBL', 'ICL', 'IDEAL', 'IDRT', 'IDYM', 'IGIHL', 'IGIL', 'ILP', 'IMAGE', 'IML', 'IMS', 'INDU', 'INIL', 'INKL', 'INMF', 'IPAK', 'IREIT', 'ISIL', 'ISL', 'ITANZ', 'ITTEFAQ', 'JATM', 'JAZZSURE', 'JDMT', 'JDWS', 'JGICL', 'JKSM', 'JLICL', 'JSBL', 'JSCL', 'JSGCL', 'JSIL', 'JSML', 'JSRR', 'JUBS', 'JVDC', 'KAKL', 'KAPCO', 'KCL', 'KEL', 'KHTC', 'KHYT', 'KML', 'KOHC', 'KOHE', 'KOHP', 'KOHTM', 'KOIL', 'KOSM', 'KPUS', 'KSBP', 'KSTM', 'KTML', 'LCI', 'LEUL', 'LIVEN', 'LOADS', 'LOTCHEM', 'LPGL', 'LPL', 'LSECL', 'LSEFSL', 'LSEVL', 'LUCK', 'MACFL', 'MACTER', 'MARI', 'MCB', 'MCBIM', 'MDTL', 'MEBL', 'MEHT', 'MERIT', 'MFFL', 'MFL', 'MFTM', 'MIRKS', 'MLCF', 'MOHE', 'MQTM', 'MRNS', 'MSCL', 'MSOT', 'MTL', 'MUBT', 'MUGHAL', 'MUREB', 'MWMP', 'MZNPETF', 'NAFL', 'NAGC', 'NATF', 'NATM', 'NBP', 'NCL', 'NCML', 'NCPL', 'NESTLE', 'NETSOL', 'NEXT', 'NGLEL', 'NICL', 'NINA', 'NITGETF', 'NMFL', 'NML', 'NNAR', 'NONS', 'NPL', 'NRL', 'NRSL', 'NSRM', 'OBOY', 'OCTOPUS', 'OGDC', 'OLPL', 'OLPM', 'OML', 'ORM', 'OTSU', 'PABC', 'PACE', 'PAEL', 'PAKD', 'PAKL', 'PAKOXY', 'PAKQATAR', 'PAKRI', 'PAKT', 'PASL', 'PASM', 'PCAL', 'PECO', 'PGLC', 'PHDL', 'PIAHCLA', 'PIAHCLB', 'PIBTL', 'PICL', 'PICT', 'PIL', 'PIM', 'PINL', 'PIOC', 'PKGI', 'PKGP', 'PKGS', 'PMRS', 'PNSC', 'POL', 'POML', 'POWER', 'PPL', 'PPP', 'PPVC', 'PQGTL', 'PREMA', 'PRET', 'PRIB', 'PRIC', 'PRL', 'PRWM', 'PSEL', 'PSO', 'PSX', 'PSYL', 'PTC', 'PTL', 'QTECH', 'QUET', 'QUICE', 'REDCO', 'REGAL', 'REWM', 'RICL', 'RMPL', 'RPL', 'RUBY', 'RUPL', 'SAIF', 'SANE', 'SANSM', 'SAPT', 'SARC', 'SASML', 'SAZEW', 'SBL', 'SCBPL', 'SCHT', 'SDOT', 'SEARL', 'SEL', 'SELECT', 'SEPL', 'SERT', 'SFAT', 'SFL', 'SGABL', 'SGF', 'SHCI', 'SHCM', 'SHDT', 'SHEZ', 'SHFA', 'SHJS', 'SHNI', 'SHSML', 'SIBL', 'SIEM', 'SINDM', 'SITC', 'SKRS', 'SLCL', 'SLGL', 'SLL', 'SLM', 'SLYT', 'SMCPL', 'SML', 'SNAI', 'SNBL', 'SNGP', 'SOYASUP', 'SPCL', 'SPEL', 'SPL', 'SPSL', 'SPWL', 'SRR', 'SRVI', 'SSGC', 'SSIC', 'SSML', 'SSOM', 'STCL', 'STJT', 'STL', 'STML', 'STPL', 'STYLERS', 'SUHJ', 'SURAJ', 'SURC', 'SUTM', 'SWL', 'SYM', 'SYS', 'SZTM', 'TAJT', 'TATM', 'TBL', 'TCORP', 'TELE', 'TGL', 'THALL', 'THCCL', 'TICL', 'TISL', 'TOMCL', 'TOWL', 'TPL', 'TPLL', 'TPLP', 'TPLRF1', 'TPLT', 'TREET', 'TRG', 'TRIBL', 'TRIPF', 'TRSM', 'TSBL', 'TSMF', 'TSML', 'TSPL', 'UBDL', 'UBL', 'UCAPM', 'UDLI', 'UDPL', 'UNIC', 'UNITY', 'UPFL', 'USMT', 'UVIC', 'WAFI', 'WAHDAT', 'WAHN', 'WASL', 'WAVES', 'WAVESAPP', 'WTL', 'YOUW', 'ZAHID', 'ZAL', 'ZELP', 'ZIL', 'ZTL', 'ZUMA']
