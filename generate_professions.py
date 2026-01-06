import os
import re

categories = {
'agriculture': ['Fieldhand', 'Cottar', 'Villein', 'Husbandman', 'Plowman', 'Yeoman', 'Gleaner', 'Sower', 'Reaper', 'Thresher', 'Gooseherd', 'Goatherd', 'Swineherd', 'Neatherd', 'Shepherd', 'Drover', 'Milkmaid', 'Dairymaid', 'Buttermaker', 'Cheesewright', 'Beekeeper', 'Apiarist', 'Orchardist', 'Vinedresser', 'Vintner', 'Hopper', 'Maltster', 'Flaxgrower', 'Retter', 'Breaker', 'Scutcher', 'Heckler', 'Linehandler', 'Towhandler', 'Linen Reeve', 'Pollinator Farmer', 'Hive Manager', 'Swarm Director', 'Insect Agriculture Master', 'Shore Farmer', 'Tidal Pool Cultivator', 'Marine Aquaculturist'],
'artisan': ['Craftling', 'Forgehand', 'Nailsmith', 'Blacksmith', 'Farrier', 'Locksmith', 'Toolmaker', 'Bladesmith', 'Weaponsmith', 'Armorer', 'Wiremaker', 'Silversmith', 'Goldsmith', 'Jeweler', 'Gemcutter', 'Engraver', 'Gilder', 'Pewterer', 'Brazier', 'Tinker', 'Chainmaker', 'Bellfounder', 'Founder', 'Woodwright', 'Basketmaker', 'Carpenter', 'Joiner', 'Cabinetmaker', 'Turner', 'Carver', 'Horner', 'Masterwright', 'Bowyer', 'Fletcher', 'Arrowsmith', 'Potter', 'Earthenware', 'Ceramicist', 'Brickmaker', 'Bricklayer', 'Mason', 'Stonemason', 'Paviour', 'Quarryman', 'Glazier', 'Glassblower', 'Stainer', 'Pinmaker', 'Needlemaker'],
'combat': ['Recruit', 'Footsoldier', 'Pikeman', 'Halberdier', 'ManAtArms', 'Swordsman', 'Knight', 'Champion', 'Armsmaster', 'Marshal', 'Rider', 'Lancer', 'Cavalry', 'Cavalier', 'KnightCav', 'ChampionCav', 'MarshalCav', 'Bowman', 'Archer', 'Crossbowman', 'Longbowman', 'Marksman', 'CaptainArch', 'MarshalArch', 'InsectFighter', 'SwarmBreaker', 'VenomHunter', 'HiveDestroyer', 'ShoreGuard', 'MarineHunter', 'DeepWaterDefender', 'Sapper', 'MinerCombat', 'Bombardier', 'SiegeEngineer', 'Siegewright', 'Seaman', 'Sailor', 'Bosun', 'Quartermaster', 'CaptainNav', 'Commodore', 'Admiral', 'InfiltratorCombat', 'SpyCombat', 'Poisoner', 'Cutthroat', 'Assassin', 'Spymaster'],
'craftsman': ['Apprentling', 'Cartwright', 'Wainwright', 'Wheelwright', 'Charioteer', 'Siegewright', 'Caulker', 'Ropemaker', 'Sailmaker', 'Rigger', 'Shipwright', 'Cooper', 'Hooper', 'JoinerCraft', 'CabinetmakerCraft', 'Furnisher', 'Ebenist', 'Coffinwright', 'Thatcher', 'Tiler', 'Roofer', 'Slater', 'Sculptor', 'Stonecarver', 'Ivorcarver', 'Statuary', 'Monumentor', 'ChitinWorker', 'CarapaceCrafter', 'VenomDistiller', 'BioluminescenceArtisan', 'CrystalWorker', 'ShellCarver', 'ElectroOrganHarvester', 'MarineBioEngineer'],
'criminal': ['Rogue', 'Cutpurse', 'Pickpocket', 'Burglar', 'Footpad', 'BrigandThief', 'OutlawThief', 'Vagabond', 'Highwayman', 'Bandit', 'BrigandHigh', 'OutlawHigh', 'Knifeman', 'CutthroatCrim', 'PoisonerCrim', 'InfiltratorCrim', 'SpyCrim', 'AssassinCrim', 'SpymasterCrim', 'Fence', 'Smuggler', 'Contrabander', 'Blackmarketeer', 'Underlord', 'Cozener', 'Mountebank', 'Counterfeiter', 'Forger', 'Kingpin', 'Poacher', 'TrapperPoach', 'OutlawPoach'],
'enforcer': ['Wardkin', 'Watchman', 'Sentry', 'Guard', 'Shieldbearer', 'Constable', 'Bailiff', 'Sheriff', 'Beadle', 'Catchpole', 'Reeve', 'Hayward', 'Magistrate', 'Justice', 'Judge', 'Turnkey', 'Gaoler', 'Torturer', 'Headsman', 'SwarmWarden', 'HiveRegulator', 'EcosystemGuardian', 'ShoreWarden', 'MarineProtector'],
'entertainer': ['Performer', 'Drummer', 'Timpanist', 'Percussionist', 'Piper', 'Flutist', 'Trumpeter', 'Hornblower', 'Fiddler', 'Harper', 'Lutanist', 'Violist', 'Minstrel', 'Bard', 'Troubadour', 'Jongleur', 'Virtuoso', 'Tumbler', 'Juggler', 'Acrobat', 'Contortionist', 'Fool', 'Jester', 'CourtJester', 'Player', 'Actor', 'Masquer', 'Playwright', 'Dancer', 'Choreographer', 'Storyteller', 'Raconteur', 'Bearward', 'Dogkeeper', 'Cockmaster', 'Dicer', 'Hazarder'],
'explorer': ['Wayfarer', 'Scout', 'Outrider', 'Pathfinder', 'Surveyor', 'Cartographer', 'Navigator', 'ExplorerMaster', 'Cabinboy', 'Deckhand', 'SailorExp', 'Mariner', 'Pilot', 'Boatswain', 'Coxswain', 'QuartermasterExp', 'Purser', 'CaptainExp', 'CommodoreExp', 'AdmiralExp', 'Delver', 'Digger', 'MinerExp', 'SapperExp', 'Quarryman', 'Prospector', 'Smelter'],
'healer': ['Lifeward', 'Nurse', 'Leech', 'Physicker', 'BarberSurgeon', 'Midwife', 'Rootdigger', 'Herbalist', 'Apothecary', 'Druggist'],
'hospitality': ['Hearthling', 'Page', 'Footman', 'Valet', 'Butler', 'StewardHosp', 'Chamberlain', 'Seneschal', 'Scullion', 'Potboy', 'Cook', 'Roaster', 'Pastrycook', 'Baker', 'Headchef', 'Cupbearer', 'Tapster', 'Alewife', 'BrewerHosp', 'VintnerHosp', 'Sommelier', 'Ostler', 'Groom', 'Stablehand', 'Taverner', 'Innkeeper', 'Hosteler', 'Chambermaid', 'Laundress', 'Housekeeper', 'Ewerer', 'Carver', 'Sewer', 'Pantler'],
'mage': ['Arcaneling', 'Apprentice', 'Adept', 'Magus', 'Spellweaver', 'Runemaster', 'Sorcerer', 'Archmage', 'Mixologist', 'Alchemist', 'Potioner', 'Enchanter', 'Artificer', 'Transmuter', 'Stargazer', 'Astronomer', 'Astrologer', 'Augur', 'Diviner', 'Oracle', 'Battlemage', 'Spellblade', 'Hexer', 'Warlock', 'Warmage', 'ArchmageWar'],
'merchant': ['Barterkin', 'Hawker', 'Peddler', 'Chapman', 'Huckster', 'Monger', 'MerchantTrade', 'Trader', 'Magnate', 'Mercer', 'Draper', 'Silkmerchant', 'Costermonger', 'Eggmonger', 'Cheesemonger', 'Fishmonger', 'ButcherMerch', 'Poulter', 'Grocer', 'Spicer', 'Salter', 'Oilman', 'Perfumer', 'Gemmerchant', 'Artdealer', 'Chandler', 'Shipchandler', 'Ironmonger', 'Woolmonger', 'Cornmonger', 'GrainFactor', 'Stapler', 'Wharfinger', 'Factor', 'Stapler', 'Runner', 'Courier', 'MessengerMerch', 'Postrider', 'Postmaster', 'Assayer', 'Moneychanger', 'Moneylender', 'Banker', 'GoldsmithMerch', 'Reckoner', 'Accountant', 'Auditor', 'TaxFarmer', 'InsectGoodsTrader', 'PollenMerchant', 'VenomTrader', 'ChitinMagnate', 'MarineGoodsTrader', 'CrystalMerchant', 'ElectroOrganTrader', 'MarineExporter'],
'scholar': ['Inkling', 'Usher', 'Pedagogue', 'Tutor', 'Schoolmaster', 'Bachelor', 'Master', 'Doctor', 'Fellow', 'Lecturer', 'Professor', 'Copyist', 'Scribe', 'Scrivener', 'Clerk', 'Notary', 'Parchmenter', 'Inkmaker', 'Archivist', 'Librarian', 'Chronicler', 'Historiographer', 'Illuminator', 'Calligrapher', 'Limner', 'Thinker', 'Philosopher', 'Theologian', 'Rhetorician', 'Sage', 'Naturalist', 'Mathematician', 'AlchemistSchol', 'Scientist', 'AstrolabeMaker', 'InsectObserver', 'Entomologist', 'SwarmBehaviorist', 'HiveMindResearcher', 'MarineObserver', 'MarineBiologist', 'ElectroBiologyResearcher', 'DeepSeaScientist'],
'spiritual': ['Neophyte', 'Acolyte', 'Deacon', 'Curate', 'Priest', 'Parson', 'Vicar', 'Rector', 'Canon', 'Bishop', 'Archbishop', 'Cardinal', 'Pope', 'Novice', 'Monk', 'Friar', 'Prior', 'Abbot', 'ScriptoriumMaster', 'IlluminatorMonk', 'Cellarer', 'BrewmasterMonk', 'Almoner', 'CharitySteward', 'NoviceNun', 'Nun', 'Prioress', 'Abbess', 'Chorister', 'Cantor', 'Bellringer', 'Sexton', 'Sacristan', 'Cellarer2', 'Almoner2', 'Infirmarer', 'Hospitaller', 'Anchorite', 'Hermit', 'Pilgrim', 'Preacher', 'Pardoner', 'Summoner', 'HerbalistSpir', 'BotanistSpir', 'NaturalistSpir', 'Druid', 'Mystic', 'Seer', 'Prophet', 'OracleSpir'],
'statesman': ['Courtling', 'Squire', 'Esquire', 'Gentleman', 'KnightNoble', 'Baronet', 'Baron', 'Viscount', 'Earl', 'Marquess', 'Duke', 'Prince', 'King', 'ReeveGov', 'BailiffGov', 'StewardGov', 'Exchequer', 'Treasurer', 'Chancellor', 'Regent', 'Pursuivant', 'Herald', 'Messenger', 'Emissary', 'Envoy', 'Ambassador', 'Diplomat', 'Solicitor', 'Attorney', 'Proctor', 'Advocate', 'Barrister', 'Coroner', 'Escheator', 'PageCourt', 'Courtier', 'ChamberlainCourt', 'SeneschalCourt', 'Affeeror', 'Weighmaster', 'Exciseman', 'Customs', 'Taxcollector'],
'survivalist': ['Wilding', 'Tracker', 'Trapper', 'Huntsman', 'Falconer', 'Warrener', 'Gamekeeper', 'Woodcutter', 'Faggoter', 'Collier', 'Lumberjack', 'Forester', 'Woodward', 'Verderer', 'Parker', 'ShoreGatherer', 'Netter', 'SparkSkitterHarvester', 'CrystalBellHarvester', 'CephalogastropodHunter', 'MantaSharkHunter', 'InsectGatherer', 'PollinatorHarvester', 'PredatorInsectHunter', 'SwarmController', 'Exterminator'],
'town-services': ['ScavengerTS', 'GongFarmer', 'Raker', 'NightsoilCollector', 'WasteMaster', 'Lamplighter', 'Linkboy', 'Ratcatcher', 'VerminController', 'Crier', 'Bellman', 'TownAnnouncer'],
'weaver': ['Threadling', 'Carder', 'Comber', 'Spinner', 'WeaverText', 'Fuller', 'Bleacher', 'Dyer', 'Seamstress', 'Tailor', 'Embroiderer', 'Lacemaker', 'Quilter', 'Hosier', 'Glover', 'Hatter', 'Milliner', 'Cobbler', 'Cordwainer', 'Rugmaker', 'Tapestrier', 'Vesturer', 'RopemakerWeav', 'Netmaker', 'Tentmaker', 'Felter', 'Loomling', 'Loomwright', 'TapestryMaster']
}

global_rules = [
('smith|forge|blade|weapon|armor', 'Smithing', 'Craft', 'Anvil'),
('wood|carpent|join|cabinet|turn|carv|bow|fletch|arrow', 'Carpentry', 'Building', 'Saw'),
('potter|ceramic|brick|mason|stone|glass|kiln', 'Crafting', 'Processing', 'Kiln'),
('jewel|gem|engrav|gild', 'Dexterity', 'Craft', 'Gem Cutter'),
('tinker|chain|bell|found', 'Smithing', 'Craft', 'Hammer'),
('tailor|seam|embroider|lace|quilt|hosier|glover|hatter|milliner|cobbler|cordwainer|rug|tapestr|vestur|ropemaker|net|tent|felter|loom', 'Tailoring', 'Craft', 'Needle'),
('cook|roast|pastry|bake|headchef', 'Cooking', 'Processing', 'Oven'),
('brew|vintner|sommelier', 'Alchemy', 'Processing', 'Barrel'),
('heal|nurse|leech|physicker|barber|midwife|rootdigger|herbalist|apothecary|druggist', 'Healing', 'Heal', 'Herb'),
('mage|arcane|apprentice|adept|magus|spellweaver|runemaster|sorcerer|archmage|mixologist|alchemist|potioner|enchanter|artificer|transmuter|stargazer|astronomer|astrologer|augur|diviner|oracle|battlemage|spellblade|hexer|warlock|warmage', 'Spellcraft', 'Special Ability', 'Wand'),
('merchant|barter|hawker|peddler|chapman|huckster|monger|trader|magnate|mercer|draper|silk|costermonger|egg|cheese|fish|butcher|poulter|grocer|spicer|salter|oil|perfumer|gem|art|chandler|ship|iron|wool|corn|grain|stapler|wharfinger|factor|runner|courier|messenger|postrider|postmaster|assayer|moneychanger|moneylender|banker|goldsmith|reckoner|accountant|auditor|tax', 'Negotiation', 'Trading', 'Coin'),
('scholar|inkling|usher|pedagogue|tutor|schoolmaster|bachelor|master|doctor|fellow|lecturer|professor|copyist|scribe|scrivener|clerk|notary|parchment|ink|archivist|librarian|chronicler|historiographer|illuminator|calligrapher|limner|thinker|philosopher|theologian|rhetorician|sage|naturalist|mathematician|scientist|astrolabe|insect|entomologist|swarm|hive|marine|biologist|electro', 'Observation', 'Inspecting', 'Book'),
('spiritual|neophyte|acolyte|deacon|curate|priest|parson|vicar|rector|canon|bishop|archbishop|cardinal|pope|novice|monk|friar|prior|abbot|scriptorium|illuminator|cellarer|brewmaster|almoner|charity|nun|prioress|abbess|chorister|cantor|bellringer|sexton|sacristan|infirmarer|hospitaller|anchorite|hermit|pilgrim|preacher|pardon|summoner|botanist|druid|mystic|seer|prophet|oracle', 'Spiritual Healing', 'Heal', 'Holy Symbol'),
('combat|recruit|foot|sword|knight|champion|armsmaster|marshal|rider|lancer|cavalry|cavalier|bowman|archer|crossbow|longbow|marksman|captain|insect|swarm|venom|hive|shore|marine|deep|sapper|miner|bombardier|siege|siegewright|seaman|sailor|bosun|quartermaster|commodore|admiral|infiltrator|spy|poisoner|cutthroat|assassin|spymaster', 'Melee', 'Attacking', 'Sword'),
('enforcer|wardkin|watchman|sentry|guard|shieldbearer|constable|bailiff|sheriff|beadle|catchpole|reeve|hayward|magistrate|justice|judge|turnkey|gaoler|torturer|headsman|warden|regulator|guardian|protector', 'Defense', 'Defending', 'Shield'),
('entertainer|performer|drummer|timpanist|percussionist|piper|flutist|trumpeter|hornblower|fiddler|harper|lutanist|violist|minstrel|bard|troubadour|jongleur|virtuoso|tumbler|juggler|acrobat|contortionist|fool|jester|court|player|actor|masquer|playwright|dancer|choreographer|storyteller|raconteur|bearward|dogkeeper|cockmaster|dicer|hazarder', 'Performance', 'Speaking', 'Instrument'),
('explorer|wayfarer|scout|outrider|pathfinder|surveyor|cartographer|navigator|explorer|cabinboy|deckhand|sailor|mariner|pilot|boatswain|coxswain|purser|captain|admiral|delver|digger|miner|sapper|quarryman|prospector|smelter', 'Navigation', 'Scout', 'Map'),
('criminal|rogue|cutpurse|pickpocket|burglar|footpad|brigand|outlaw|vagabond|highwayman|bandit|knifeman|poisoner|spymaster|fence|smuggler|contrabander|blackmarketeer|underlord|cozener|mountebank|counterfeiter|forger|kingpin|poacher|trapper', 'Stealth', 'Special Ability', 'Lockpick'),
('hospitality|hearthling|page|footman|valet|butler|steward|chamberlain|seneschal|scullion|potboy|cupbearer|tapster|alewife|ostler|groom|stablehand|taverner|innkeeper|hosteler|chambermaid|laundress|housekeeper|ewerer|carver|sewer|pantler', 'Communication', 'Speaking', 'Key'),
('statesman|courtling|squire|esquire|gentleman|baronet|baron|viscount|earl|marquess|duke|prince|king|reeve|bailiff|steward|exchequer|treasurer|chancellor|regent|pursuivant|herald|messenger|emissary|envoy|ambassador|diplomat|solicitor|attorney|proctor|advocate|barrister|coroner|escheator|page|courtier|chamberlain|seneschal|affeeror|weighmaster|exciseman|customs|taxcollector', 'Leadership', 'Speaking', 'Seal'),
('survivalist|wilding|tracker|trapper|huntsman|falconer|warrener|gamekeeper|woodcutter|faggoter|collier|lumberjack|forester|woodward|verderer|parker|shore|netter|spark|crystal|cephalogastropod|manta|insect|pollinator|predator|swarm|exterminator', 'Tracking', 'Hunt', 'Trap'),
('town|scavenger|gong|farmer|raker|nightsoil|waste|lamplighter|linkboy|ratcatcher|vermin|crier|bellman|announcer', 'Observation', 'Inspecting', 'Lantern'),
('craftsman|apprentling|cartwright|wainwright|wheelwright|charioteer|siegewright|caulker|ropemaker|sailmaker|rigger|shipwright|cooper|hooper|thatcher|tiler|roofer|slater|sculptor|stonecarver|ivorcarver|statuary|monumentor|chitin|carapace|venom|bioluminescence|crystal|shell|electro|marine|bio', 'Carpentry', 'Building', 'Hammer'),
('weaver|threadling|carder|comber|spinner|weaver|fuller|bleacher|dyer|seamstress|embroiderer|lacemaker|quilter|hosier|glover|hatter|milliner|cobbler|cordwainer|rugmaker|tapestrier|vesturer|ropemaker|netmaker|tentmaker|felter|loomling|loomwright|tapestry', 'Tailoring', 'Craft', 'Loom')
]

category_base = {
'agriculture': {'skills': ['Farming'], 'actions': ['Gathering', 'Planting', 'Harvesting'], 'items': ['Hoe']},
'artisan': {'skills': ['Smithing', 'Carpentry', 'Tailoring'], 'actions': ['Processing', 'Building', 'Craft'], 'items': ['Hammer', 'Anvil', 'Loom']},
'combat': {'skills': ['Melee', 'Archery', 'Defense'], 'actions': ['Attacking', 'Defending', 'Dodging'], 'items': ['Sword', 'Bow', 'Shield']},
'craftsman': {'skills': ['Carpentry', 'Smithing'], 'actions': ['Building', 'Processing'], 'items': ['Hammer', 'Saw']},
'criminal': {'skills': ['Stealth', 'Negotiation'], 'actions': ['Special Ability', 'Trading'], 'items': ['Lockpick', 'Coin']},
'enforcer': {'skills': ['Defense', 'Leadership'], 'actions': ['Defending', 'Speaking'], 'items': ['Shield', 'Badge']},
'entertainer': {'skills': ['Performance', 'Communication'], 'actions': ['Speaking', 'Special Ability'], 'items': ['Instrument', 'Costume']},
'explorer': {'skills': ['Navigation', 'Tracking'], 'actions': ['Scout', 'Hunt'], 'items': ['Map', 'Compass']},
'healer': {'skills': ['Healing', 'Alchemy'], 'actions': ['Heal', 'Processing'], 'items': ['Herb', 'Potion']},
'hospitality': {'skills': ['Cooking', 'Communication'], 'actions': ['Processing', 'Speaking'], 'items': ['Oven', 'Key']},
'mage': {'skills': ['Spellcraft', 'Alchemy'], 'actions': ['Special Ability', 'Processing'], 'items': ['Wand', 'Potion']},
'merchant': {'skills': ['Negotiation', 'Communication'], 'actions': ['Trading', 'Speaking'], 'items': ['Coin', 'Scale']},
'scholar': {'skills': ['Observation', 'Communication'], 'actions': ['Inspecting', 'Speaking'], 'items': ['Book', 'Quill']},
'spiritual': {'skills': ['Spiritual Healing', 'Communication'], 'actions': ['Heal', 'Speaking'], 'items': ['Holy Symbol', 'Book']},
'statesman': {'skills': ['Leadership', 'Negotiation'], 'actions': ['Speaking', 'Trading'], 'items': ['Seal', 'Document']},
'survivalist': {'skills': ['Tracking', 'Farming'], 'actions': ['Hunt', 'Gathering'], 'items': ['Trap', 'Knife']},
'town-services': {'skills': ['Observation', 'Communication'], 'actions': ['Inspecting', 'Speaking'], 'items': ['Lantern', 'Bell']},
'weaver': {'skills': ['Tailoring', 'Dexterity'], 'actions': ['Craft', 'Processing'], 'items': ['Loom', 'Needle']}
}

for category, professions in categories.items():
    content = f'# {category.title()} Professions\n\n'
    for profession in professions:
        level = min(5, professions.index(profession) // 5 + 1)
        skills = set()
        for s in category_base[category]['skills']:
            skills.add((s, level, 'Core skill'))
        actions = set()
        for a in category_base[category]['actions']:
            actions.add((a, 'Associated Skills', str(level)))
        items = set()
        for i in category_base[category]['items']:
            items.add((i, 'Usage requirements', 'Associated actions or skills'))
        for rule in global_rules:
            if re.search(rule[0], profession.lower()):
                skills.add((rule[1], level, 'Specialized skill'))
                actions.add((rule[2], rule[1], str(level)))
                items.add((rule[3], 'Specialized usage', rule[2]))
        skills_table = '| Skill | Required Level | Progression Notes |\n|-------|----------------|-------------------|\n' + '\n'.join(f'| {s[0]} | {s[1]} | {s[2]} |' for s in sorted(skills))
        actions_table = '| Action | Associated Skills | Required Skill Levels |\n|--------|------------------|-----------------------|\n' + '\n'.join(f'| {a[0]} | {a[1]} | {a[2]} |' for a in sorted(actions))
        items_table = '| Item | Usage Requirements | Associated Actions or Skills |\n|------|-------------------|------------------------------|\n' + '\n'.join(f'| {i[0]} | {i[1]} | {i[2]} |' for i in sorted(items))
        content += f'## {profession}\n\n### Skills\n\n{skills_table}\n\n### Actions\n\n{actions_table}\n\n### Items\n\n{items_table}\n\n'
    os.makedirs('documents/04-agents/professions/markdown', exist_ok=True)
    with open(f'documents/04-agents/professions/markdown/{category}.md', 'w') as f:
        f.write(content)
