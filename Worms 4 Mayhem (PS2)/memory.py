from pycheevos.core.helpers import *
from dataclasses import dataclass

@dataclass(frozen=True)
class Memory:
    SET_CREATED_WITH_THE_HELP_OF_PYCHEEVOS_SCRIPTS = (0x000000)
    """
    [General Game Notes] Set created with the help of PyCheevos scripts
    See github below for source code and further information
    https://github.com/wormi-ra/RA-Scripts/tree/main/Worms%204%20Mayhem%20(PS2)

    This game's memory share many similarities with Worms 3D as it uses the same engine.
    This game uses LUA scripts during missions.
    LUA memory is documented at $0xdf7884
    Scripts can be extracted from the game ROM and serve as a great resource to develop achievements.

    Most of the time, using LUA memory in achievement logic is unnecessary as the game stores most infos in a global hashmap called XDataResourceManager that is used to communicate between the game engine and  LUA scripts through the use of GetData(), SetData() or *Container() LUA functions.
    This hashmap is documented at $0x6f7910

    All hashmap entries have been dumped in the following CSV file:
    https://github.com/wormi-ra/RA-Scripts/blob/main/Worms%204%20Mayhem%20(PS2)/data/xdata.csv
    """

    ASSEMBLY_GAME_SPEED = byte(0x3b2550)
    """
    [8-bit] Assembly | Game Speed
    addiu a1,zero,0x28

    0x28 = 1.0x Speed
    0x14 = 0.5x Speed (50 FPS Patch)
    """

    LAST_PLACED_SENTRY_GUN = dword(0x5aa2ec)
    """
    [32-bit Pointer] Last Placed Sentry Gun
    0x0 = No sentry gun placed
    +0x78 = [32-bit] Sentry Health
    . 0x4b = Full Health (75)
    . Can go negative
    +0x7c = [32-bit] Target Worm ID
    . 0xffffffff = None
    . 0x0-0xf = Target Worm ID
    """

    LANGUAGE = byte(0x5c77c4)
    """
    [8-bit] Language
    0x00 = English
    0x03 = French
    0x04 = German
    0x05 = Italian
    0x09 = Spanish
    """

    UI_RELATED_BASE_POINTER = dword(0x5c9b6c)
    """
    [32-bit Pointer] UI Related Base Pointer
    +0xc4 = [32-bit] Selected Story Chapter Index
    +0x9c = [32-bit Pointer]
    ++0x134 = [32-bit Pointer] Attract Mode Text
    .. Pointer to the "Press START button" text
    .. 0x0 = Disabled
    +++0xb = [8-bit] [Bitfield] Text State
    ... Bit7 = Text Displayed
    """

    GLOBAL_FRAME_COUNTER = dword(0x6f7100)
    """
    [32-bit] Global Frame Counter
    """

    GLOBAL_PLAYING_FRAME_COUNTER = dword(0x6f7104)
    """
    [32-bit] Global Playing Frame Counter
    Pauses during loading times
    """

    STATE_LOADING = dword(0x6f719c)
    """
    [32-bit] [Boolean] State | Loading
    0x0 = Not Loading
    0x1 = Loading
    """

    XDATARESOURCEMANAGER = dword(0x6f7910)
    """
    [32-bit Pointer] XDataResourceManager
    +0x18 = [32-bit Pointer] Pointer to Hashmap
    ++0x0 = [8000x4 bytes] [Array] XDataResource Hashmap
    .. Array of 8000 32-bit pointers in a deterministic order based on their key name
    .. Should always point to $0xde74c0 with a regular PCSX2 config
    .. but some users seems to have the address shifted in some cases so we have to use this base pointer
    .. Some pointers can be null because there is more reserved slots than actual keys
    .. Dump of all keys with their associated base pointers:
    .. https://github.com/wormi-ra/RA-Scripts/blob/main/Worms%204%20Mayhem%20(PS2)/data/xdata.csv
    ++|0x0 = [32-bit Pointer] XDataResourceDescriptor
    ++|+0x4 = [32-bit Pointer] XDataResourceDetails
    ++|++0x18 = [32-bit Pointer] Key
    ++|+++0x0 = [ASCII] Key String
    ++|++0x1c = [32-bit] Data
    ..... Can be a pointer or a value depending on resource type
    ..... Individual code notes are duplicated at $0xde74c0 - $0xdef1c0 for convenience
    ++0x14 = [32-bit Pointer] Story.DestructAndServe | $0xde74d4
    ++0x88 = [32-bit Pointer] Lock.Tash.Afro.B | $0xde7548
    ++0x9c = [32-bit Pointer] Lock.Tash.Afro.G | $0xde755c
    ++0xd0 = [32-bit Pointer] Lock.Tash.Afro.R | $0xde7590
    ++0xe4 = [32-bit Pointer] Lock.Hat.Punk.Y | $0xde75a4
    ++0xe8 = [32-bit Pointer] C.Story.TinCanWally | $0xde75a8
    ++0x210 = [32-bit Pointer] Lock.Face.NHS | $0xde76d0
    ++0x2a0 = [32-bit Pointer] Crate.Index | $0xde7760
    ++0x2d0 = [32-bit Pointer] Lock.Scheme.RootNShoot | $0xde7790
    ++0x310 = [32-bit Pointer] Lock.Hat.Spacesuit | $0xde77d0
    ++0x34c = [32-bit Pointer] Lock.T.Story.TurkishDelights | $0xde780c
    ++0x350 = [32-bit Pointer] Lock.T.Challenge.CrateCollect | $0xde7810
    ++0x394 = [32-bit Pointer] Lock.T.Story.Saboteurs | $0xde7854
    ++0x414 = [32-bit Pointer] Lock.Story.Saboteurs | $0xde78d4
    ++0x418 = [32-bit Pointer] C.Story.MineAllMine | $0xde78d8
    ++0x430 = [32-bit Pointer] Jetpack.Fuel | $0xde78f0
    ++0x450 = [32-bit Pointer] Airstrike.TargetPoint | $0xde7910
    ++0x49c = [32-bit Pointer] Lock.Sound.Gameshow | $0xde795c
    ++0x4c8 = [32-bit Pointer] Lock.T.Story.NoRoomForError | $0xde7988
    ++0x558 = [32-bit Pointer] C.Story.CrateEscape | $0xde7a18
    ++0x56c = [32-bit Pointer] Lock.Tash.Cowboy.Bk | $0xde7a2c
    ++0x578 = [32-bit Pointer] Lock.Weapon.IcarusPotion | $0xde7a38
    ++0x610 = [32-bit Pointer] Lock.Hat.Arabian.D | $0xde7ad0
    ++0x624 = [32-bit Pointer] Lock.Hat.Party | $0xde7ae4
    ++0x648 = [32-bit Pointer] Lock.Hat.Arabian.R | $0xde7b08
    ++0x64c = [32-bit Pointer] Lock.Map.Saboteurs | $0xde7b0c
    ++0x65c = [32-bit Pointer] Lock.Hat.Arabian.W | $0xde7b1c
    ++0x6cc = [32-bit Pointer] Awards | $0xde7b8c
    ++0x6d0 = [32-bit Pointer] C.Story.CarpetCapers | $0xde7b90
    ++0x6d8 = [32-bit Pointer] Lock.Story.DestructAndServe | $0xde7b98
    ++0x710 = [32-bit Pointer] WXD.Level.Current | $0xde7bd0
    ++0x72c = [32-bit Pointer] Lock.T.Challenge.JetPack | $0xde7bec
    ++0x730 = [32-bit Pointer] Lock.Map.HoldUntil | $0xde7bf0
    ++0x748 = [32-bit Pointer] Lock.Tash.Cowboy.B | $0xde7c08
    ++0x75c = [32-bit Pointer] Lock.Tash.Cowboy.G | $0xde7c1c
    ++0x794 = [32-bit Pointer] Lock.Hands.Pirate | $0xde7c54
    ++0x80c = [32-bit Pointer] Lock.Face.Rayban2 | $0xde7ccc
    ++0x848 = [32-bit Pointer] Lock.Hat.Wizard.Gr | $0xde7d08
    ++0x854 = [32-bit Pointer] Lock.Sound.Wizard | $0xde7d14
    ++0x860 = [32-bit Pointer] HUD.Counter.Value | $0xde7d20
    ++0x8c8 = [32-bit Pointer] Lock.Scheme.Darksider | $0xde7d88
    ++0x910 = [32-bit Pointer] Lock.T.Story.WindyWizard | $0xde7dd0
    ++0x930 = [32-bit Pointer] Lock.Map.GhostHill | $0xde7df0
    ++0xaec = [32-bit Pointer] C.Challenge.JetPack | $0xde7fac
    ++0xb00 = [32-bit Pointer] C.Challenge.SSheep | $0xde7fc0
    ++0xb48 = [32-bit Pointer] FCS.GameOver | $0xde8008
    ++0xb90 = [32-bit Pointer] Lock.Sound.Scott | $0xde8050
    ++0xbf8 = [32-bit Pointer] C.Challenge.Shotgun | $0xde80b8
    ++0xc0c = [32-bit Pointer] Lock.Weapon.InflatableScouser | $0xde80cc
    ++0xca4 = [32-bit Pointer] C.Story.ChuteToVictory | $0xde8164
    ++0xcec = [32-bit Pointer] RoundTimeRemaining | $0xde81ac
    ++0xd40 = [32-bit Pointer] Lock.Deathmatch.10 | $0xde8200
    ++0xde4 = [32-bit Pointer] Lock.Face.Matrix | $0xde82a4
    ++0xea4 = [32-bit Pointer] Lock.Hat.Baseball.Gy | $0xde8364
    ++0xeb8 = [32-bit Pointer] Lock.Story.DoomCanyon | $0xde8378
    ++0xf4c = [32-bit Pointer] Story.Saboteurs | $0xde840c
    ++0xf8c = [32-bit Pointer] Lock.Hat.AmericanFootball.S | $0xde844c
    ++0xfa4 = [32-bit Pointer] Lock.Hat.AmericanFootball.Y | $0xde8464
    ++0x100c = [32-bit Pointer] C.Challenge.Icarus | $0xde84cc
    ++0x1014 = [32-bit Pointer] DamagedWorm.Id | $0xde84d4
    ++0x1050 = [32-bit Pointer] Lock.Face.3D | $0xde8510
    ++0x108c = [32-bit Pointer] Lock.T.Challenge.Icarus | $0xde854c
    ++0x1098 = [32-bit Pointer] Lock.Hat.Baseball.Pe | $0xde8558
    ++0x10cc = [32-bit Pointer] PersistStats | $0xde858c
    ++0x10d8 = [32-bit Pointer] RoundStats | $0xde8598
    ++0x1110 = [32-bit Pointer] Lock.Hat.Wizard | $0xde85d0
    ++0x1114 = [32-bit Pointer] C.Story.StormTheCastle | $0xde85d4
    ++0x1124 = [32-bit Pointer] Lock.Face.XRay | $0xde85e4
    ++0x1178 = [32-bit Pointer] Lock.Sound.BluesMan | $0xde8638
    ++0x118c = [32-bit Pointer] Lock.Map.TurkishDelights | $0xde864c
    ++0x1250 = [32-bit Pointer] C.Story.DinerMight | $0xde8710
    ++0x1318 = [32-bit Pointer] C.Story.DestructAndServe | $0xde87d8
    ++0x1374 = [32-bit Pointer] Lock.Sound.Wiseworm | $0xde8834
    ++0x138c = [32-bit Pointer] C.Story.TurkishDelights | $0xde884c
    ++0x1410 = [32-bit Pointer] Lock.Scheme.Standard | $0xde88d0
    ++0x142c = [32-bit Pointer] Lock.Scheme.KitchenSink | $0xde88ec
    ++0x14d0 = [32-bit Pointer] Lock.Map.LandWormsForgot | $0xde8990
    ++0x14fc = [32-bit Pointer] Lock.Hat.Afro | $0xde89bc
    ++0x1584 = [32-bit Pointer] Lock.T.Deathmatch.1 | $0xde8a44
    ++0x1588 = [32-bit Pointer] Lock.Set.Professor | $0xde8a48
    ++0x158c = [32-bit Pointer] Lock.T.Deathmatch.2 | $0xde8a4c
    ++0x1590 = [32-bit Pointer] Lock.T.Deathmatch.3 | $0xde8a50
    ++0x1598 = [32-bit Pointer] Lock.T.Deathmatch.4 | $0xde8a58
    ++0x159c = [32-bit Pointer] Lock.T.Deathmatch.5 | $0xde8a5c
    ++0x15a0 = [32-bit Pointer] Lock.T.Deathmatch.6 | $0xde8a60
    ++0x15a4 = [32-bit Pointer] Lock.T.Deathmatch.7 | $0xde8a64
    ++0x15a8 = [32-bit Pointer] Lock.T.Deathmatch.8 | $0xde8a68
    ++0x15ac = [32-bit Pointer] Lock.T.Deathmatch.9 | $0xde8a6c
    ++0x15d4 = [32-bit Pointer] Lock.Map.GibbonTake | $0xde8a94
    ++0x1604 = [32-bit Pointer] C.Deathmatch.1 | $0xde8ac4
    ++0x1608 = [32-bit Pointer] C.Deathmatch.2 | $0xde8ac8
    ++0x160c = [32-bit Pointer] C.Deathmatch.3 | $0xde8acc
    ++0x1610 = [32-bit Pointer] C.Deathmatch.4 | $0xde8ad0
    ++0x1614 = [32-bit Pointer] C.Deathmatch.5 | $0xde8ad4
    ++0x1618 = [32-bit Pointer] C.Deathmatch.6 | $0xde8ad8
    ++0x161c = [32-bit Pointer] C.Deathmatch.7 | $0xde8adc
    ++0x1620 = [32-bit Pointer] C.Deathmatch.8 | $0xde8ae0
    ++0x1624 = [32-bit Pointer] C.Deathmatch.9 | $0xde8ae4
    ++0x1688 = [32-bit Pointer] Lock.Map.NoRoomForError | $0xde8b48
    ++0x1764 = [32-bit Pointer] Lock.T.Story.TinCanWally | $0xde8c24
    ++0x183c = [32-bit Pointer] Lock.Hands.Knight.Gn | $0xde8cfc
    ++0x18f8 = [32-bit Pointer] Lock.Scheme.AllAction | $0xde8db8
    ++0x190c = [32-bit Pointer] Lock.T.Story.BridgeThieves | $0xde8dcc
    ++0x194c = [32-bit Pointer] Lock.T.Story.TraitorousWaters | $0xde8e0c
    ++0x1a94 = [32-bit Pointer] Lock.Hat.Pirate | $0xde8f54
    ++0x1ad4 = [32-bit Pointer] Lock.Sound.Whoopsie | $0xde8f94
    ++0x1b14 = [32-bit Pointer] Lock.Map.JoustAboutIt | $0xde8fd4
    ++0x1b78 = [32-bit Pointer] Lock.T.Challenge.Navigation | $0xde9038
    ++0x1b8c = [32-bit Pointer] Lock.Sound.Classic | $0xde904c
    ++0x1ba4 = [32-bit Pointer] Lock.Hat.Cowboy | $0xde9064
    ++0x1c38 = [32-bit Pointer] Lock.Hands.Pirate.Gn | $0xde90f8
    ++0x1c4c = [32-bit Pointer] Lock.Challenge.Icarus | $0xde910c
    ++0x1ca4 = [32-bit Pointer] Lock.Map.ChuteToVictory | $0xde9164
    ++0x1ca8 = [32-bit Pointer] Lock.Story.TinCanWally | $0xde9168
    ++0x1cb8 = [32-bit Pointer] Lock.Hat.Crown | $0xde9178
    ++0x1ccc = [32-bit Pointer] Lock.Story.TurkishDelights | $0xde918c
    ++0x1cf0 = [32-bit Pointer] Lock.Face.NHS.Bl | $0xde91b0
    ++0x1d24 = [32-bit Pointer] Lock.Map.TinCanWally | $0xde91e4
    ++0x1d30 = [32-bit Pointer] Lock.Hat.Baseball | $0xde91f0
    ++0x1d6c = [32-bit Pointer] Lock.Hands.Pirate.Bk | $0xde922c
    ++0x1dc8 = [32-bit Pointer] Lock.Hat.BluesBrother | $0xde9288
    ++0x1e18 = [32-bit Pointer] Lock.Hands.White | $0xde92d8
    ++0x1f10 = [32-bit Pointer] Lock.Map.WindyWizard | $0xde93d0
    ++0x1f34 = [32-bit Pointer] Lock.Scheme.HolyGrail | $0xde93f4
    ++0x1f94 = [32-bit Pointer] Lock.Story.GibbonTake | $0xde9454
    ++0x2018 = [32-bit Pointer] C.Challenge.SniperRifle | $0xde94d8
    ++0x2058 = [32-bit Pointer] Lock.Sound.ArabianThief | $0xde9518
    ++0x2098 = [32-bit Pointer] Lock.T.Challenge.SniperRifle | $0xde9558
    ++0x20fc = [32-bit Pointer] DamageTypeTaken | $0xde95bc
    ++0x2198 = [32-bit Pointer] Lock.Map.RobInTheHood | $0xde9658
    ++0x2214 = [32-bit Pointer] Lock.Story.CrateEscape | $0xde96d4
    ++0x22cc = [32-bit Pointer] Lock.Hat.Pigtails | $0xde978c
    ++0x2358 = [32-bit Pointer] Story.DinerMight | $0xde9818
    ++0x2398 = [32-bit Pointer] Lock.Weapon.HolyHandGrenade | $0xde9858
    ++0x23c0 = [32-bit Pointer] Lock.Award.0 | $0xde9880
    ++0x23c4 = [32-bit Pointer] Lock.Award.1 | $0xde9884
    ++0x23c8 = [32-bit Pointer] Lock.Award.2 | $0xde9888
    ++0x23cc = [32-bit Pointer] Lock.Award.3 | $0xde988c
    ++0x23d0 = [32-bit Pointer] Lock.Award.4 | $0xde9890
    ++0x23d4 = [32-bit Pointer] Lock.Award.5 | $0xde9894
    ++0x23d8 = [32-bit Pointer] Lock.Award.6 | $0xde9898
    ++0x23dc = [32-bit Pointer] Lock.Award.7 | $0xde989c
    ++0x23e0 = [32-bit Pointer] Lock.Award.8 | $0xde98a0
    ++0x23e4 = [32-bit Pointer] Lock.Award.9 | $0xde98a4
    ++0x243c = [32-bit Pointer] Lock.Challenge.Shotgun | $0xde98fc
    ++0x248c = [32-bit Pointer] Lock.Hands.Bones | $0xde994c
    ++0x249c = [32-bit Pointer] Lock.Hat.HelmetKing | $0xde995c
    ++0x24d8 = [32-bit Pointer] Lock.Face.Monocle | $0xde9998
    ++0x24e4 = [32-bit Pointer] Lock.Story.ChuteToVictory | $0xde99a4
    ++0x2514 = [32-bit Pointer] Lock.Map.NiceToSiege | $0xde99d4
    ++0x254c = [32-bit Pointer] Audio.Vol.Music | $0xde9a0c
    ++0x255c = [32-bit Pointer] TurnTimeRemaining | $0xde9a1c
    ++0x2578 = [32-bit Pointer] Lock.Map.HighNoon | $0xde9a38
    ++0x2610 = [32-bit Pointer] Lock.T.Story.JoustAboutIt | $0xde9ad0
    ++0x26a4 = [32-bit Pointer] Lock.Hands.Cowboy | $0xde9b64
    ++0x26f0 = [32-bit Pointer] Lock.Story.GhostHill | $0xde9bb0
    ++0x2794 = [32-bit Pointer] C.Story.NiceToSiege | $0xde9c54
    ++0x27d4 = [32-bit Pointer] WXFE.Shop.Balance | $0xde9c94
    ++0x2814 = [32-bit Pointer] Lock.Story.Escape | $0xde9cd4
    ++0x28d0 = [32-bit Pointer] Lock.Map.TraitorousWaters | $0xde9d90
    ++0x28d4 = [32-bit Pointer] C.Story.TraitorousWaters | $0xde9d94
    ++0x28f8 = [32-bit Pointer] Lock.T.Story.DoomCanyon | $0xde9db8
    ++0x29e4 = [32-bit Pointer] Lock.Sound.Cowboy | $0xde9ea4
    ++0x2a50 = [32-bit Pointer] Lock.Map.DinerMight | $0xde9f10
    ++0x2a90 = [32-bit Pointer] Lock.Hat.RedBeret | $0xde9f50
    ++0x2a98 = [32-bit Pointer] Lock.T.Story.LandWormsForgot | $0xde9f58
    ++0x2b34 = [32-bit Pointer] Lock.Sound.CaveWorm | $0xde9ff4
    ++0x2b38 = [32-bit Pointer] Weapon.GraphicalLaunchLocation | $0xde9ff8
    ++0x2b54 = [32-bit Pointer] Lock.Face.Pirate | $0xdea014
    ++0x2b70 = [32-bit Pointer] Lock.T.Story.GhostHill | $0xdea030
    ++0x2bd8 = [32-bit Pointer] Lock.Hat.Pigtails.Bnd | $0xdea098
    ++0x2cc8 = [32-bit Pointer] Lock.Face.NHS.R | $0xdea188
    ++0x2cd0 = [32-bit Pointer] Lock.Story.WindyWizard | $0xdea190
    ++0x2cdc = [32-bit Pointer] Lock.Face.NHS.W | $0xdea19c
    ++0x2f38 = [32-bit Pointer] Lock.Hat.RocketMan | $0xdea3f8
    ++0x2f78 = [32-bit Pointer] Lock.Map.DoomCanyon | $0xdea438
    ++0x2f8c = [32-bit Pointer] Lock.Story.ValleyOfDinoWorms | $0xdea44c
    ++0x2fb8 = [32-bit Pointer] Lock.Hat.Fashion | $0xdea478
    ++0x2fe8 = [32-bit Pointer] Lock.Map.CrateEscape | $0xdea4a8
    ++0x2fec = [32-bit Pointer] C.Story.LandWormsForgot | $0xdea4ac
    ++0x3028 = [32-bit Pointer] Lock.Map.DestructAndServe | $0xdea4e8
    ++0x3094 = [32-bit Pointer] DeadWorm.Id | $0xdea554
    ++0x3138 = [32-bit Pointer] Lock.T.Story.HighNoon | $0xdea5f8
    ++0x3140 = [32-bit Pointer] C.Deathmatch.10 | $0xdea600
    ++0x3190 = [32-bit Pointer] Lock.Hat.Wizard.D | $0xdea650
    ++0x3198 = [32-bit Pointer] GameLogic.CurrentScript | $0xdea658
    ++0x31c8 = [32-bit Pointer] Lock.Hat.Wizard.R | $0xdea688
    ++0x31d4 = [32-bit Pointer] Lock.Map.MineAllMine | $0xdea694
    ++0x3218 = [32-bit Pointer] Lock.Hat.USMarine | $0xdea6d8
    ++0x32a4 = [32-bit Pointer] Lock.Hat.Bunny | $0xdea764
    ++0x3304 = [32-bit Pointer] Lock.Deathmatch.1 | $0xdea7c4
    ++0x3308 = [32-bit Pointer] Lock.Deathmatch.2 | $0xdea7c8
    ++0x330c = [32-bit Pointer] Lock.Deathmatch.3 | $0xdea7cc
    ++0x3314 = [32-bit Pointer] Lock.Deathmatch.4 | $0xdea7d4
    ++0x3318 = [32-bit Pointer] Lock.Deathmatch.5 | $0xdea7d8
    ++0x331c = [32-bit Pointer] Lock.Deathmatch.6 | $0xdea7dc
    ++0x3320 = [32-bit Pointer] Lock.Deathmatch.7 | $0xdea7e0
    ++0x3324 = [32-bit Pointer] Lock.Deathmatch.8 | $0xdea7e4
    ++0x3328 = [32-bit Pointer] Lock.Deathmatch.9 | $0xdea7e8
    ++0x34b8 = [32-bit Pointer] Lock.T.Challenge.Shotgun | $0xdea978
    ++0x3604 = [32-bit Pointer] Lock.Hat.WW1 | $0xdeaac4
    ++0x3608 = [32-bit Pointer] Lock.Hat.WW2 | $0xdeaac8
    ++0x372c = [32-bit Pointer] Lock.Hat.Cowboy.Bk | $0xdeabec
    ++0x374c = [32-bit Pointer] C.Story.ValleyOfDinoWorms | $0xdeac0c
    ++0x3790 = [32-bit Pointer] Lock.Sound.Knight | $0xdeac50
    ++0x3808 = [32-bit Pointer] Lock.Scheme.MegaPower | $0xdeacc8
    ++0x3888 = [32-bit Pointer] Lock.Hat.Pigtails.R | $0xdead48
    ++0x3894 = [32-bit Pointer] Lock.T.Story.DestructAndServe | $0xdead54
    ++0x3898 = [32-bit Pointer] C.Story.WindyWizard | $0xdead58
    ++0x38a4 = [32-bit Pointer] Lock.Hands.White.Y | $0xdead64
    ++0x38d0 = [32-bit Pointer] Lock.Hands.White.D | $0xdead90
    ++0x38fc = [32-bit Pointer] Lock.Scheme.Pro | $0xdeadbc
    ++0x394c = [32-bit Pointer] Lock.Map.BridgeThieves | $0xdeae0c
    ++0x3a54 = [32-bit Pointer] Lock.Hat.Police | $0xdeaf14
    ++0x3b4c = [32-bit Pointer] C.Story.Saboteurs | $0xdeb00c
    ++0x3bd0 = [32-bit Pointer] Lock.Tash.Scott | $0xdeb090
    ++0x3c14 = [32-bit Pointer] Lock.Weapon.SniperRifle | $0xdeb0d4
    ++0x3d00 = [32-bit Pointer] Lock.Hands.Spacesuit.P | $0xdeb1c0
    ++0x3d48 = [32-bit Pointer] Lock.Hands.Spacesuit.B | $0xdeb208
    ++0x3d54 = [32-bit Pointer] Lock.Story.StormTheCastle | $0xdeb214
    ++0x3d5c = [32-bit Pointer] Lock.Hands.Spacesuit.G | $0xdeb21c
    ++0x3dcc = [32-bit Pointer] Lock.Face.Elvis.R | $0xdeb28c
    ++0x3dd0 = [32-bit Pointer] Lock.Face.Elvis.S | $0xdeb290
    ++0x3e0c = [32-bit Pointer] Lock.Face.Elvis | $0xdeb2cc
    ++0x3e1c = [32-bit Pointer] Lock.Tash.Viking | $0xdeb2dc
    ++0x3fe4 = [32-bit Pointer] Lock.T.Story.CrateEscape | $0xdeb4a4
    ++0x40d4 = [32-bit Pointer] Lock.Sound.Astronaut | $0xdeb594
    ++0x419c = [32-bit Pointer] Lock.Set.Horror | $0xdeb65c
    ++0x41fc = [32-bit Pointer] C.Story.FastFoodDino | $0xdeb6bc
    ++0x4238 = [32-bit Pointer] Lock.Hands.Punk.Gn | $0xdeb6f8
    ++0x42d0 = [32-bit Pointer] Lock.Hands.Ringed | $0xdeb790
    ++0x42fc = [32-bit Pointer] Lock.Tash.Afro | $0xdeb7bc
    ++0x4398 = [32-bit Pointer] Lock.Map.Escape | $0xdeb858
    ++0x4530 = [32-bit Pointer] Lock.Hat.Spacesuit.Bl | $0xdeb9f0
    ++0x454c = [32-bit Pointer] Story.BridgeThieves | $0xdeba0c
    ++0x45ac = [32-bit Pointer] Lock.Face.Elvis.Bk | $0xdeba6c
    ++0x45cc = [32-bit Pointer] Lock.Map.TrainingGrounds | $0xdeba8c
    ++0x4634 = [32-bit Pointer] Lock.Hat.AmericanFootball.Bl | $0xdebaf4
    ++0x4688 = [32-bit Pointer] Lock.Tash.Small.Br | $0xdebb48
    ++0x46a8 = [32-bit Pointer] Lock.Hat.Spacesuit.Gy | $0xdebb68
    ++0x4710 = [32-bit Pointer] Lock.Hat.Baseball.C | $0xdebbd0
    ++0x474c = [32-bit Pointer] Lock.Hat.Baseball.P | $0xdebc0c
    ++0x4754 = [32-bit Pointer] Lock.Hat.Baseball.R | $0xdebc14
    ++0x4788 = [32-bit Pointer] Lock.Tash.Curly.B | $0xdebc48
    ++0x479c = [32-bit Pointer] Lock.Tash.Curly.G | $0xdebc5c
    ++0x47c8 = [32-bit Pointer] ShotPower | $0xdebc88
    ++0x47cc = [32-bit Pointer] Lock.Story.BridgeThieves | $0xdebc8c
    ++0x47d0 = [32-bit Pointer] Lock.Tash.Curly.R | $0xdebc90
    ++0x487c = [32-bit Pointer] C.Story.HighNoon | $0xdebd3c
    ++0x4888 = [32-bit Pointer] Lock.Tash.Small.R | $0xdebd48
    ++0x489c = [32-bit Pointer] Lock.Tash.Small.W | $0xdebd5c
    ++0x48a4 = [32-bit Pointer] Lock.Tash.Cowboy | $0xdebd64
    ++0x48cc = [32-bit Pointer] C.Story.BridgeThieves | $0xdebd8c
    ++0x48e0 = [32-bit Pointer] Audio.Vol.Speech | $0xdebda0
    ++0x4900 = [32-bit Pointer] Lock.Face.Star.P | $0xdebdc0
    ++0x4928 = [32-bit Pointer] Lock.Face.Star.Z | $0xdebde8
    ++0x4940 = [32-bit Pointer] Lock.Challenge.SSheep | $0xdebe00
    ++0x4970 = [32-bit Pointer] Lock.Face.Star.L | $0xdebe30
    ++0x49a4 = [32-bit Pointer] Lock.Scheme.Strategy | $0xdebe64
    ++0x49d4 = [32-bit Pointer] Girder.TotalNumberPlaced | $0xdebe94
    ++0x4aac = [32-bit Pointer] Lock.Challenge.JetPack | $0xdebf6c
    ++0x4b20 = [32-bit Pointer] ActiveWormIndex | $0xdebfe0
    ++0x4b5c = [32-bit Pointer] Story.CrateEscape | $0xdec01c
    ++0x4bd8 = [32-bit Pointer] FE.CurrentMenu | $0xdec098
    ++0x4c38 = [32-bit Pointer] Lock.Map.ReSubmission | $0xdec0f8
    ++0x4c48 = [32-bit Pointer] Lock.Sound.Builder | $0xdec108
    ++0x4c54 = [32-bit Pointer] Lock.Map.TopSecret | $0xdec114
    ++0x4d08 = [32-bit Pointer] Lock.Face.Star | $0xdec1c8
    ++0x4f1c = [32-bit Pointer] Lock.Hat.Viking | $0xdec3dc
    ++0x4f30 = [32-bit Pointer] C.Story.GhostHill | $0xdec3f0
    ++0x4f74 = [32-bit Pointer] WXD.CurrentTutorial | $0xdec434
    ++0x4f94 = [32-bit Pointer] Lock.T.Story.Escape | $0xdec454
    ++0x50dc = [32-bit Pointer] Lock.Scheme.Bng | $0xdec59c
    ++0x515c = [32-bit Pointer] Lock.Hands.Pirate.W | $0xdec61c
    ++0x5180 = [32-bit Pointer] Lock.T.Challenge.SSheep | $0xdec640
    ++0x52c4 = [32-bit Pointer] Lock.Tutorial1 | $0xdec784
    ++0x52c8 = [32-bit Pointer] Lock.Tutorial2 | $0xdec788
    ++0x52cc = [32-bit Pointer] Lock.Tutorial3 | $0xdec78c
    ++0x5338 = [32-bit Pointer] Lock.Face.Rayban | $0xdec7f8
    ++0x5400 = [32-bit Pointer] Lock.Face.XRay.P | $0xdec8c0
    ++0x540c = [32-bit Pointer] Lock.Face.XRay.S | $0xdec8cc
    ++0x5424 = [32-bit Pointer] Lock.Face.XRay.Y | $0xdec8e4
    ++0x5464 = [32-bit Pointer] C.Challenge.Accuracy | $0xdec924
    ++0x5478 = [32-bit Pointer] Lock.Challenge.Navigation | $0xdec938
    ++0x5498 = [32-bit Pointer] Lock.T.Story.MineAllMine | $0xdec958
    ++0x5518 = [32-bit Pointer] Lock.Sound.Meme | $0xdec9d8
    ++0x55a4 = [32-bit Pointer] Lock.Scheme.Mystery | $0xdeca64
    ++0x5640 = [32-bit Pointer] Lock.Hat.Spacesuit.P | $0xdecb00
    ++0x56d0 = [32-bit Pointer] Lock.Hands.Spacesuit | $0xdecb90
    ++0x57c8 = [32-bit Pointer] Lock.Hands.White.Br | $0xdecc88
    ++0x584c = [32-bit Pointer] Lock.Map.CarpetCapers | $0xdecd0c
    ++0x5a10 = [32-bit Pointer] C.Story.RobInTheHood | $0xdeced0
    ++0x5bc4 = [32-bit Pointer] Lock.Hat.QueenOfSheba | $0xded084
    ++0x5bec = [32-bit Pointer] Lock.Hands.Cowboy.Bk | $0xded0ac
    ++0x5c08 = [32-bit Pointer] Lock.Sound.Gangster | $0xded0c8
    ++0x5c3c = [32-bit Pointer] Lock.Sound.Disco | $0xded0fc
    ++0x5cc8 = [32-bit Pointer] Lock.Hat.Builder | $0xded188
    ++0x5d0c = [32-bit Pointer] Lock.Story.TraitorousWaters | $0xded1cc
    ++0x5d58 = [32-bit Pointer] Lock.Hands.FuManChu | $0xded218
    ++0x5d5c = [32-bit Pointer] Lock.Story.MineAllMine | $0xded21c
    ++0x5d60 = [32-bit Pointer] Lock.T.Story.GibbonTake | $0xded220
    ++0x5db0 = [32-bit Pointer] Lock.Hat.Punk.Bl | $0xded270
    ++0x5e0c = [32-bit Pointer] Lock.Hat.Punk.Gr | $0xded2cc
    ++0x5e20 = [32-bit Pointer] LevelDetailsName | $0xded2e0
    ++0x5e78 = [32-bit Pointer] C.Story.DoomCanyon | $0xded338
    ++0x5e90 = [32-bit Pointer] C.Story.JoustAboutIt | $0xded350
    ++0x5ea0 = [32-bit Pointer] Trigger.Index | $0xded360
    ++0x5f90 = [32-bit Pointer] Lock.Challenge.CrateCollect | $0xded450
    ++0x6010 = [32-bit Pointer] Lock.Story.DinerMight | $0xded4d0
    ++0x60dc = [32-bit Pointer] Lock.Scheme.Shopping | $0xded59c
    ++0x6114 = [32-bit Pointer] Lock.Map.StormTheCastle | $0xded5d4
    ++0x6180 = [32-bit Pointer] Lock.Hat.Bishop | $0xded640
    ++0x61c8 = [32-bit Pointer] Lock.Hat.Cowboy2 | $0xded688
    ++0x61d0 = [32-bit Pointer] C.Challenge.CrateCollect | $0xded690
    ++0x62a0 = [32-bit Pointer] Lock.Hat.Scottish | $0xded760
    ++0x62d0 = [32-bit Pointer] Lock.Hands.Knight | $0xded790
    ++0x634c = [32-bit Pointer] Lock.Hat.Prehistoric | $0xded80c
    ++0x635c = [32-bit Pointer] MatchStats | $0xded81c
    ++0x63b0 = [32-bit Pointer] Lock.Hat.AmericanFootball | $0xded870
    ++0x6418 = [32-bit Pointer] Lock.Challenge.SniperRifle | $0xded8d8
    ++0x646c = [32-bit Pointer] Lock.Tash.Viking.Bk | $0xded92c
    ++0x6508 = [32-bit Pointer] Lock.Sound.Scouser | $0xded9c8
    ++0x65e0 = [32-bit Pointer] CurrentTeamIndex | $0xdedaa0
    ++0x66d0 = [32-bit Pointer] WXD.CoinsAwarded | $0xdedb90
    ++0x6708 = [32-bit Pointer] Lock.Tash.Viking.R | $0xdedbc8
    ++0x6714 = [32-bit Pointer] C.Story.Escape | $0xdedbd4
    ++0x6728 = [32-bit Pointer] Lock.Sound.Bobby | $0xdedbe8
    ++0x675c = [32-bit Pointer] Lock.Tash.Viking.G | $0xdedc1c
    ++0x6794 = [32-bit Pointer] Lock.Hat.Chinese | $0xdedc54
    ++0x67a0 = [32-bit Pointer] Audio.Vol.Sfx | $0xdedc60
    ++0x6890 = [32-bit Pointer] Lock.Story.JoustAboutIt | $0xdedd50
    ++0x68d0 = [32-bit Pointer] Lock.Story.CarpetCapers | $0xdedd90
    ++0x68ec = [32-bit Pointer] Lock.Hat.Punk | $0xdeddac
    ++0x6a1c = [32-bit Pointer] Lock.Hands.Knight.W | $0xdededc
    ++0x6a38 = [32-bit Pointer] Lock.Hat.Arabian | $0xdedef8
    ++0x6a5c = [32-bit Pointer] Lock.Hands.Knight.G | $0xdedf1c
    ++0x6a64 = [32-bit Pointer] Lock.Challenge.Accuracy | $0xdedf24
    ++0x6a70 = [32-bit Pointer] Lock.Hat.Pigtails.Bl | $0xdedf30
    ++0x6a7c = [32-bit Pointer] Lock.Map.FastFoodDino | $0xdedf3c
    ++0x6a80 = [32-bit Pointer] Lock.EasterEgg.0 | $0xdedf40
    ++0x6a84 = [32-bit Pointer] Lock.EasterEgg.1 | $0xdedf44
    ++0x6a88 = [32-bit Pointer] Lock.EasterEgg.2 | $0xdedf48
    ++0x6a8c = [32-bit Pointer] Lock.EasterEgg.3 | $0xdedf4c
    ++0x6a94 = [32-bit Pointer] Lock.EasterEgg.4 | $0xdedf54
    ++0x6c98 = [32-bit Pointer] Lock.Weapon.BubbleTrouble | $0xdee158
    ++0x6d38 = [32-bit Pointer] C.Challenge.Navigation | $0xdee1f8
    ++0x6d88 = [32-bit Pointer] C.Tutorial.1 | $0xdee248
    ++0x6d98 = [32-bit Pointer] C.Tutorial.2 | $0xdee258
    ++0x6d9c = [32-bit Pointer] C.Tutorial.3 | $0xdee25c
    ++0x6e04 = [32-bit Pointer] Lock.Tash.SafetyPin | $0xdee2c4
    ++0x6ec8 = [32-bit Pointer] Lock.Hat.Cowboy.R | $0xdee388
    ++0x6ed0 = [32-bit Pointer] Lock.T.Story.ValleyOfDinoWorms | $0xdee390
    ++0x6ee0 = [32-bit Pointer] Lock.Hat.Cowboy.W | $0xdee3a0
    ++0x6f90 = [32-bit Pointer] Lock.T.Story.RobInTheHood | $0xdee450
    ++0x6fe8 = [32-bit Pointer] Lock.Tash.Curly | $0xdee4a8
    ++0x7084 = [32-bit Pointer] Lock.T.Deathmatch.10 | $0xdee544
    ++0x7110 = [32-bit Pointer] Lock.Story.LandWormsForgot | $0xdee5d0
    ++0x7114 = [32-bit Pointer] Lock.Story.RobInTheHood | $0xdee5d4
    ++0x718c = [32-bit Pointer] DATA.TeamBarracks | $0xdee64c
    ++0x71c8 = [32-bit Pointer] Lock.Story.NoRoomForError | $0xdee688
    ++0x7234 = [32-bit Pointer] Lock.Set.Dinoworm | $0xdee6f4
    ++0x7254 = [32-bit Pointer] Lock.Tash.Chinese | $0xdee714
    ++0x7270 = [32-bit Pointer] Lock.Hat.Skull | $0xdee730
    ++0x72d0 = [32-bit Pointer] Lock.T.Story.DinerMight | $0xdee790
    ++0x72e8 = [32-bit Pointer] Lock.T.Challenge.Accuracy | $0xdee7a8
    ++0x7388 = [32-bit Pointer] Lock.Face.Pirate.R | $0xdee848
    ++0x738c = [32-bit Pointer] C.Story.NoRoomForError | $0xdee84c
    ++0x739c = [32-bit Pointer] Lock.Face.Pirate.W | $0xdee85c
    ++0x7410 = [32-bit Pointer] Lock.Sound.SecretAgent | $0xdee8d0
    ++0x7458 = [32-bit Pointer] Lock.Face.Pirate.Be | $0xdee918
    ++0x7460 = [32-bit Pointer] ElapsedRoundTime | $0xdee920
    ++0x74b8 = [32-bit Pointer] Lock.Tash.Small.Bln | $0xdee978
    ++0x74fc = [32-bit Pointer] Lock.Story.FastFoodDino | $0xdee9bc
    ++0x7508 = [32-bit Pointer] Lock.Hands.Cowboy.R | $0xdee9c8
    ++0x751c = [32-bit Pointer] Lock.Hands.Cowboy.W | $0xdee9dc
    ++0x7538 = [32-bit Pointer] Lock.Set.Alien | $0xdee9f8
    ++0x767c = [32-bit Pointer] Lock.T.Story.FastFoodDino | $0xdeeb3c
    ++0x7714 = [32-bit Pointer] Lock.T.Story.NiceToSiege | $0xdeebd4
    ++0x7788 = [32-bit Pointer] Lock.Scheme.Beginner | $0xdeec48
    ++0x77d8 = [32-bit Pointer] Lock.Story.NiceToSiege | $0xdeec98
    ++0x7824 = [32-bit Pointer] Lock.Hat.Hockey | $0xdeece4
    ++0x7840 = [32-bit Pointer] Lock.Face.NVision | $0xdeed00
    ++0x7854 = [32-bit Pointer] Lock.T.Story.StormTheCastle | $0xdeed14
    ++0x7938 = [32-bit Pointer] Lock.Story.HighNoon | $0xdeedf8
    ++0x79d0 = [32-bit Pointer] Lock.Map.UniversityChallenged | $0xdeee90
    ++0x79d4 = [32-bit Pointer] C.Story.GibbonTake | $0xdeee94
    ++0x7a1c = [32-bit Pointer] Lock.Hat.Baseball.T17 | $0xdeeedc
    ++0x7a34 = [32-bit Pointer] Lock.Set.Cyberworm | $0xdeeef4
    ++0x7a40 = [32-bit Pointer] Lock.Award.10 | $0xdeef00
    ++0x7a44 = [32-bit Pointer] Lock.Award.11 | $0xdeef04
    ++0x7a48 = [32-bit Pointer] Lock.Award.12 | $0xdeef08
    ++0x7a4c = [32-bit Pointer] Lock.Award.13 | $0xdeef0c
    ++0x7a50 = [32-bit Pointer] Lock.Award.14 | $0xdeef10
    ++0x7ae4 = [32-bit Pointer] Lock.T.Story.ChuteToVictory | $0xdeefa4
    ++0x7b10 = [32-bit Pointer] Lock.Hat.Helmet | $0xdeefd0
    ++0x7bc0 = [32-bit Pointer] Lock.Hat.FlatCap | $0xdef080
    ++0x7be4 = [32-bit Pointer] Lock.Hat.SovietArmy | $0xdef0a4
    ++0x7c4c = [32-bit Pointer] Lock.T.Story.CarpetCapers | $0xdef10c
    ++0x7c6c = [32-bit Pointer] Lock.Hands.Punk | $0xdef12c
    ++0x7c9c = [32-bit Pointer] Lock.Hands.Punk.G | $0xdef15c
    ++0x7cc8 = [32-bit Pointer] Lock.Hands.Punk.R | $0xdef188
    ++0x7cd0 = [32-bit Pointer] Lock.Map.ValleyOfDinoWorms | $0xdef190
    """

    STATE_GAME_INITIALIZED = dword(0x6fadac)
    """
    [32-bit] [Boolean] State | Game Initialized
    0x0 = Uninitialized
    0x1 = Initialized
    """

    EMPTY_STRING = byte(0x6fb77e)
    """
    [8-bit] [ASCII] Empty String
    Empty strings always points here
    0x0 = Null character
    """

    FMV_FRAME_COUNTER = dword(0x6fbcc4)
    """
    [32-bit] FMV Frame Counter
    0x0 = Not watching a FMV
    """

    GAME_STATE = dword(0x805b1c)
    """
    [32-bit Pointer] Game State
    +0x14 = [32-bit Pointer] Pointer to Lua memory
    ++0x0
    +++0x564 = [32-bit Pointer] Pointer to Base Lua Pointer
    ... Refer to $0xdf7884
    +0x38 = [8-bit] [Boolean] Game Paused
    .0x0 = Unpaused
    .0x1 = Paused
    """

    INGAME_POINTER = dword(0x9876e8)
    """
    [32-bit Pointer] Ingame Pointer
    0x0 = Not Ingame
    """

    WORM_DATA_INSTANCES_ARRAY = (0x989d28)
    """
    [16x4 bytes] Worm Data Instances Array
    |0x0 = [32-bit Pointer] Worm Data Pointer
    |+0x4
    |++0x1c = [32-bit Pointer] WormDataContainer
    |+++0x48 = [32-bit] [Float] Horizontal Angle
    |+++0x98 = [32-bit] [Float] X Position
    |+++0x9c = [32-bit] [Float] Y Position
    |+++0xa0 = [32-bit] [Float] Z Position
    |+++0xb4 = [32-bit] [Float] Vertical Angle
    |+++0xc0 = [32-bit] Internal Timer (milliseconds)
    |+++0xd8 = [32-bit] Selected Weapon
    .... 0x0 = None
    .... 0x1 = Bazooka
    .... 0x2 = Grenade
    .... 0x3 = Cluster Bomb
    .... 0x4 = Air Strike
    .... 0x5 = Dynamite
    .... 0x6 = Holy Hand Grenade
    .... 0x7 = Banana Bomb
    .... 0x8 = Land Mine
    .... 0x9 = Shotgun
    .... 0xa = Baseball Bat
    .... 0xb = Prod
    .... 0xc = Fire Punch
    .... 0xd = Homing Missile
    .... 0xe = Flood
    .... 0xf = Sheep
    .... 0x10 = Gas Canister
    .... 0x11 = Old Woman
    .... 0x12 = Concrete Donkey
    .... 0x13 = Super Sheep
    .... 0x14 = Starburst
    .... 0x15 = Custom Weapon
    .... 0x16 = Alien Abduction
    .... 0x17 = Fatkins Strike
    .... 0x18 = Inflatable Scouser
    .... 0x19 = Tail Nail
    .... 0x1a = Poison Arrow
    .... 0x1b = Sentry Gun
    .... 0x1c = Sniper
    .... 0x1d = Bovine Blitz
    .... 0x22 = Girder
    .... 0x23 = Ninja Rope
    .... 0x24 = Parachute
    .... 0x25 = Jetpack
    .... 0x26 = Skip Go
    .... 0x27 = Surrender
    .... 0x28 = Worm Select
    .... 0x29 = Icarus Potion
    .... 0x2a = Bubble Trouble
    |+++0xdc = [32-bit Pointer] Voice ID
    |++++0x0 = [ASCII] Voice ID String
    |+++0xec = [32-bit] Pending Poison Damage
    .... 0x0 = Unpoisoned
    |+++0x104 = [32-bit Pointer] Worm Name
    |++++0x0 = [ASCII] Worm Name String
    |+++0x108 = [32-bit] Animation State
    .... 0x0 = Idle/Walking
    .... 0x1 = Preparing to jump
    .... 0x2 = Jumping
    .... 0x3 = Falling
    .... 0x4 = Climbing Step
    .... 0x5 = Using Utility (See Utility State)
    .... 0x6 = Inactive (Waiting for turn)
    .... 0x8 = Drowning
    |+++0x10c = [8-bit] [Bitfield] State [0]
    .... Bit0 = Has Jumped or Left Ground Once
    .... Bit2 = Is Invicible (Also when about to explode before death)
    .... Bit3 = Inside Protective Bubble
    .... Bit4 = Can't Move Vertically (Tail Nail)
    .... Bit5 = Can't Move Horizontally (Tail Nail)
    .... Bit6 = Icarus Wings Deployed
    .... Bit7 = Take Less Damage (Shield icon)
    |+++0x10d = [8-bit] [Bitfield] State [1]
    .... Bit0 = Is Vital (Wormpot)
    .... Bit1 = Is Vampire (Wormpot)
    .... Bit2 = Alien Abduction Effect
    .... Bit3 = Infinite Health (Wormpot)
    .... Bit4 = Can't Jump
    .... Bit6 = Inside Alien Abduction UFO
    .... Bit7 = No Fall Damage
    |+++0x110 = [8-bit] [Bitfield] Utility State
    .... Bit0 = Using Jetpack
    .... Bit1 = Using Parachute
    .... Bit2 = Using Starburst
    .... Bit3 = Using Ninja Rope
    .... Bit6 = Using Teleporter
    |+++0x11e = [16-bit] Health
    |+++0x128 = [8-bit] [Boolean] Is Stuck
    .... 0x0 = Can Move
    .... 0x1 = Can't Move
    |+++0x129 = [8-bit] [Boolean] Can Use Poison Arrow
    |+++0x12a = [8-bit] Worm Index
    .... 0x1-0x6 = Worm Index (relative to team)
    |+++0x12b = [8-bit] Team ID
    |+++0x12e = [8-bit] [Boolean] Can Use Homing Missile
    |+++0x12f = [8-bit] [Boolean] Is Active
    .... 0x0 = Dead or Inactive
    .... 0x1 = Active
    |+++0x131 = [8-bit] [Boolean] Can Use Fire Punch
    |+++0x132 = [8-bit] [Boolean] Can Use Prod
    |+++0x133 = [8-bit] [Boolean] Can Use Baseball Bat
    |+++0x134 = [8-bit] [Boolean] Can Use Shotgun
    |+++0x135 = [8-bit] [Boolean] Can Use Land Mine
    |+++0x136 = [8-bit] [Boolean] Can Use Banana Bomb
    |+++0x137 = [8-bit] [Boolean] Can Use Ninja Rope
    |+++0x138 = [8-bit] [Boolean] Can Use Dynamite
    |+++0x139 = [8-bit] [Boolean] Can Use Air Strike
    |+++0x13a = [8-bit] [Boolean] Can Use Cluster Bomb
    |+++0x13b = [8-bit] [Boolean] Can Use Grenade
    |+++0x13c = [8-bit] [Boolean] Can Use Bazooka
    |+++0x140 = [8-bit] [Boolean] Can Use Flood
    |+++0x141 = [8-bit] [Boolean] Can Use Icarus Potion
    |+++0x142 = [8-bit] [Boolean] Can Use Worm Select
    |+++0x143 = [8-bit] [Boolean] Can Use Surrender
    |+++0x144 = [8-bit] [Boolean] Can Use Skip Go
    |+++0x145 = [8-bit] [Boolean] Can Use Jet Pack
    |+++0x148 = [8-bit] [Boolean] Can Use Parachute
    |+++0x149 = [8-bit] [Boolean] Can Use Holy Hand Grenade
    |+++0x14b = [8-bit] [Boolean] Can Use Girder
    |+++0x14c = [8-bit] [Boolean] Can Use Super Sheep
    |+++0x14d = [8-bit] [Boolean] Can Use Concrete Donkey
    |+++0x14e = [8-bit] [Boolean] Can Use Old Woman
    |+++0x14f = [8-bit] [Boolean] Can Use Gas Canister
    |+++0x152 = [8-bit] [Boolean] Can Use Sheep
    |+++0x156 = [8-bit] [Boolean] Can Use Bubble Trouble
    |+++0x157 = [8-bit] [Boolean] Can Use Bovine Blitz
    |+++0x158 = [8-bit] [Boolean] Can Use Sniper Rifle
    |+++0x159 = [8-bit] [Boolean] Can Use Sentry Gun
    |+++0x15c = [8-bit] [Boolean] Can Use Tail Nail
    |+++0x15d = [8-bit] [Boolean] Can Use Inflatable Scouser
    |+++0x15e = [8-bit] [Boolean] Can Use Fatkins Strike
    |+++0x15f = [8-bit] [Boolean] Can Use Alien Abduction
    |+++0x160 = [8-bit] [Boolean] Can Use Starburst
    |+++0x161 = [8-bit] [Boolean] Can Use Custom Weapon
    """

    WORM_INVENTORY_INSTANCES_ARRAY = (0x989d68)
    """
    [16x4 bytes] Worm Inventory Instances Array
    Worm specific inventory, only used on CPU-controlled worms in some missions.
    Note that the final ammo count for a given worm can be different, all inventory types are summed up as such:
    Final Inventory = Alliance Inventory + Team Inventory + Worm Inventory
    |0x0 = [32-bit Pointer] Pointer to Worm Inventory
    |+0x4
    |++0x1c = [32-bit Pointer] WeaponInventory
    |+++0x14 = [1x41 bytes] Weapon Ammo Data
    .... A value of 0xff means infinite ammo
    |+++|0x0 = [8-bit] Ammo | Girder
    |+++|0x1 = [8-bit] Ammo | Super Sheep
    |+++|0x2 = [8-bit] Ammo | Concrete Donkey
    |+++|0x3 = [8-bit] Ammo | Old Woman
    |+++|0x4 = [8-bit] Ammo | Gas Canister
    |+++|0x5 = [8-bit] Ammo | Sheep
    |+++|0x6 = [8-bit] Ammo | Flood
    |+++|0x7 = [8-bit] Ammo | Homing Missile
    |+++|0x8 = [8-bit] Ammo | Fire Punch
    |+++|0x9 = [8-bit] Ammo | Prod
    |+++|0xa = [8-bit] Ammo | Baseball Bat
    |+++|0xb = [8-bit] Ammo | Shotgun
    |+++|0xc = [8-bit] Ammo | Land Mine
    |+++|0xd = [8-bit] Ammo | Banana Bomb
    |+++|0xe = [8-bit] Ammo | Holy Hand Grenade
    |+++|0xf = [8-bit] Ammo | Dynamite
    |+++|0x10 = [8-bit] Ammo | Air Strike
    |+++|0x11 = [8-bit] Ammo | Cluster Bomb
    |+++|0x12 = [8-bit] Ammo | Grenade
    |+++|0x13 = [8-bit] Ammo | Bubble Trouble
    |+++|0x14 = [8-bit] Ammo | Unused
    |+++|0x15 = [8-bit] Ammo | Bazooka
    |+++|0x16 = [8-bit] Ammo | Bovine Blitz
    |+++|0x17 = [8-bit] Ammo | Sniper Rifle
    |+++|0x18 = [8-bit] Ammo | Sentry Gun
    |+++|0x19 = [8-bit] Ammo | Poison Arrow
    |+++|0x1a = [8-bit] Ammo | Unused
    |+++|0x1b = [8-bit] Ammo | Tail Nail
    |+++|0x1c = [8-bit] Ammo | Inflatable Scouser
    |+++|0x1d = [8-bit] Ammo | Fatkins Strike
    |+++|0x1e = [8-bit] Ammo | Alien Abduction
    |+++|0x1f = [8-bit] Ammo | Starburst
    |+++|0x20 = [8-bit] Ammo | Custom Weapon
    |+++|0x21 = [8-bit] Ammo | Icarus Potion
    |+++|0x22 = [8-bit] Ammo | Worm Select
    |+++|0x23 = [8-bit] Ammo | Surrender
    |+++|0x24 = [8-bit] Ammo | Skip Go
    |+++|0x25 = [8-bit] Ammo | Jet Pack
    |+++|0x26 = [8-bit] Ammo | Unused
    |+++|0x27 = [8-bit] Ammo | Parachute
    |+++|0x28 = [8-bit] Ammo | Ninja Rope
    """

    WORM_AI_PARAMS_INSTANCES_ARRAY = (0x989da8)
    """
    [16x4 bytes] Worm AI Params Instances Array
    Setting this pointer to null will make CPU worms skip their turn (and crash the game on the next round)
    |0x0 = [32-bit Pointer] Worm AI Params Pointer
    |+0x4
    |++0x1c = [32-bit Pointer] AIParams
    ... Contains data related to CPU-controlled worms AI
    """

    TEAM_DATA_INSTANCES_ARRAY = (0x989de8)
    """
    [4x4 bytes] Team Data Instances Array
    (DRM::g_pTeamInstances)
    |0x0 = [32-bit Pointer] Team Instance Pointer
    |+0x4
    |++0x1c = [32-bit Pointer] TeamDataContainer
    |+++0x20 = [32-bit Pointer] Costume | Face ID
    |++++0x0 = [ASCII] Face ID String
    |+++0x24 = [32-bit Pointer] Costume | Hand ID
    |++++0x0 = [ASCII] Hand ID String
    |+++0x28 = [32-bit Pointer] Costume | Eyes ID
    |++++0x0 = [ASCII] Eyes ID String
    |+++0x2c = [32-bit Pointer] Costume | Head ID
    |++++0x0 = [ASCII] Head ID String
    |+++0x30 = [32-bit Pointer] Flag ID
    |++++0x0 = [ASCII] Flag ID String
    |+++0x38 = [32-bit Pointer] Team Name
    |++++0x0 = [ASCII] Team Name String
    |+++0x3c = [8-bit] [Boolean] Is Local?
    |+++0x3d = [8-bit] CPU Difficulty
    .... 0x0 = Human
    .... 0x1 = Bad
    .... 0x2 = OK
    .... 0x3 = Good
    .... 0x4 = Very Good
    .... 0x5 = Perfect
    |+++0x3f = [8-bit] [Boolean] Team Surrendered
    |+++0x41 = [8-bit] Grave Index
    |+++0x43 = [8-bit] [Boolean] Is CPU Controlled
    .... 0x0 = Human
    .... 0x1 = CPU
    |+++0x45 = [8-bit] Allied Group
    .... 0x1-0x4 = Alliance
    """

    TEAM_INSTANCES_INVENTORY_ARRAY = (0x989df8)
    """
    [4x4 bytes] Team Instances Inventory Array
    (DRM::g_pTeamInventoryInstances)
    This is the default starting inventory in missions.
    Note that the final ammo count for a given worm can be different, all inventory types are summed up as such:
    Final Inventory = Alliance Inventory + Team Inventory + Worm Inventory
    |0x0 = [32-bit Pointer] Team Instance Inventory
    |+0x4
    |++0x1c = [32-bit Pointer] WeaponInventory
    |+++0x14 = [41 bytes] [Array] Weapon Ammo Data
    .... Refer to $0x989d68
    """

    TEAM_PERSIST_INSTANCES_ARRAY = (0x989e08)
    """
    [4x4 bytes] Team Persist Instances Array
    (DRM::g_pTeamPersistInstances)
    Most likely used for storing scores between rounds in multiplayer games
    |0x0 = [32-bit Pointer] Team Persist Instance
    |+0x4
    |++0x1c = [32-bit Pointer] TeamPersistDataContainer
    |+++0x14 = [32-bit] Rounds Won
    """

    ALLIANCE_INSTANCES_INVENTORY_ARRAY = (0x989e18)
    """
    [4x4 bytes] Alliance Instances Inventory Array
    (DRM::g_pAllianceInventoryInstances)
    Shared inventory between teams of the same color.
    This is the default inventory when receiving ammo from crates in missions.
    All inventory types are summed up as such:
    Final Inventory = Alliance Inventory + Team Inventory + Worm Inventory
    |0x0 = [32-bit Pointer] Alliance Instance Inventory
    |+0x4
    |++0x1c = [32-bit Pointer] WeaponInventory
    |+++0x14 = [41 bytes] [Array] Weapon Ammo Data
    .... Refer to $0x989d68
    """

    CONTROLLER_STATE = byte(0x98a330)
    """
    [8-bit] Controller State
    0x0 = Unplugged
    0x6 = Plugged
    """

    CONTROLLER_BUTTON_PRESSED_PRIMARY = byte(0x98a340)
    """
    [8-bit] [Bitfield] Controller | Button Pressed Primary
    Bit0 = L2
    Bit1 = R2
    Bit2 = L1
    Bit3 = R1
    Bit4 = Triangle
    Bit5 = O
    Bit6 = X
    Bit7 = Square
    """

    CONTROLLER_BUTTON_PRESSED_SECONDARY = byte(0x98a341)
    """
    [8-bit] [Bitfield] Controller | Button Pressed Secondary
    Bit0 = Select
    Bit1 = L3
    Bit2 = R3
    Bit3 = Start
    Bit4 = D-Pad Up
    Bit5 = D-Pad Right
    Bit6 = D-Pad Down
    Bit7 = D-Pad Left
    """

    DYNAMIC_MEMORY = (0x9935a4)
    """
    [General Game Notes] Dynamic Memory
    ___________________
    Start of dynamic memory
    ___________________
    """

    HASHMAP_SIZE = dword(0xde74b0)
    """
    [32-bit] Hashmap Size
    0x1f40 = 8000
    Hashmap starts at $0xde74c0
    """

    HASHMAP_STORYDESTRUCTANDSERVE = dword(0xde74d4)
    """
    [32-bit Pointer] Hashmap | Story.DestructAndServe
    +0x4
    ++0x1c = [32-bit Pointer] Story Mission Definition | Destruct And Serve
    .. Refer to $0xde9818
    """

    HASHMAP_LOCKTASHAFROB = dword(0xde7548)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Afro.B
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Afro.B (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHAFROG = dword(0xde755c)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Afro.G
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Afro.G (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHAFROR = dword(0xde7590)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Afro.R
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Afro.R (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATPUNKY = dword(0xde75a4)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Punk.Y
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Punk.Y
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYTINCANWALLY = dword(0xde75a8)
    """
    [32-bit Pointer] Hashmap | C.Story.TinCanWally
    +0x4
    ++0x1c = [32-bit] Completion Counter | Tin Can Wally
    """

    HASHMAP_LOCKFACENHS = dword(0xde76d0)
    """
    [32-bit Pointer] Hashmap | Lock.Face.NHS
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | NHS (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CRATEINDEX = dword(0xde7760)
    """
    [32-bit Pointer] Hashmap | Crate.Index
    +0x4
    ++0x1c = [32-bit] Crate Index used to spawn crates in missions
    .. 0xffffffff = Default Value
    """

    HASHMAP_LOCKSCHEMEROOTNSHOOT = dword(0xde7790)
    """
    [32-bit Pointer] Hashmap | Lock.Scheme.RootNShoot
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Game Styles | RootNShoot
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATSPACESUIT = dword(0xde77d0)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Spacesuit
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Spacesuit (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYTURKISHDELIGHTS = dword(0xde780c)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.TurkishDelights
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.TurkishDelights
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTCHALLENGECRATECOLLECT = dword(0xde7810)
    """
    [32-bit Pointer] Hashmap | Lock.T.Challenge.CrateCollect
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Challenge.CrateCollect
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYSABOTEURS = dword(0xde7854)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.Saboteurs
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.Saboteurs
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYSABOTEURS = dword(0xde78d4)
    """
    [32-bit Pointer] Hashmap | Lock.Story.Saboteurs
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | Saboteurs
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYMINEALLMINE = dword(0xde78d8)
    """
    [32-bit Pointer] Hashmap | C.Story.MineAllMine
    +0x4
    ++0x1c = [32-bit] Completion Counter | Mine All Mine
    """

    HASHMAP_JETPACKFUEL = dword(0xde78f0)
    """
    [32-bit Pointer] Hashmap | Jetpack.Fuel
    +0x4
    ++0x1c = [32-bit] Jetpack Fuel
    .. 1 Ingame Unit = 500
    """

    HASHMAP_AIRSTRIKETARGETPOINT = dword(0xde7910)
    """
    [32-bit Pointer] Hashmap | Airstrike.TargetPoint
    +0x4
    ++0x1c = [32-bit] [Float] Airstrike Target Point X
    .. Updates when aiming with any airstrike weapon
    ++0x20 = [32-bit] [Float] Airstrike Target Point Y
    ++0x24 = [32-bit] [Float] Airstrike Target Point Z
    """

    HASHMAP_LOCKSOUNDGAMESHOW = dword(0xde795c)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.Gameshow
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | Gameshow (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYNOROOMFORERROR = dword(0xde7988)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.NoRoomForError
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.NoRoomForError
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYCRATEESCAPE = dword(0xde7a18)
    """
    [32-bit Pointer] Hashmap | C.Story.CrateEscape
    +0x4
    ++0x1c = [32-bit] Completion Counter | The Crate Escape
    """

    HASHMAP_LOCKTASHCOWBOYBK = dword(0xde7a2c)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Cowboy.Bk
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Cowboy.Bk (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKWEAPONICARUSPOTION = dword(0xde7a38)
    """
    [32-bit Pointer] Hashmap | Lock.Weapon.IcarusPotion
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Weapons | IcarusPotion
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATARABIAND = dword(0xde7ad0)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Arabian.D
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Arabian.D
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATPARTY = dword(0xde7ae4)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Party
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Party (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATARABIANR = dword(0xde7b08)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Arabian.R
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Arabian.R
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPSABOTEURS = dword(0xde7b0c)
    """
    [32-bit Pointer] Hashmap | Lock.Map.Saboteurs
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | Saboteurs
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATARABIANW = dword(0xde7b1c)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Arabian.W
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Arabian.W
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_AWARDS = dword(0xde7b8c)
    """
    [32-bit Pointer] Hashmap | Awards
    +0x4
    ++0x1c
    +++0x14
    ++++0x40 = [32-bit] [Boolean] Trophy | Gold Damage
    ++++0x44 = [32-bit] [Boolean] Trophy | 4 Bagger
    ++++0x48 = [32-bit] [Boolean] Trophy | Big Blast
    ++++0x4c = [32-bit] [Boolean] Trophy | Magic Bullet
    ++++0x50 = [32-bit] [Boolean] Trophy | The Beast Within
    ++++0x54 = [32-bit] [Boolean] Trophy | Silver Damage
    ++++0x58 = [32-bit] [Boolean] Trophy | 3 Bagger
    ++++0x5c = [32-bit] [Boolean] Trophy | Hot Foot
    ++++0x60 = [32-bit] [Boolean] Trophy | Animal Lover
    ++++0x64 = [32-bit] [Boolean] Trophy | Weapon Specialist
    ++++0x68 = [32-bit] [Boolean] Trophy | Bronze Damage
    ++++0x6c = [32-bit] [Boolean] Trophy | Body Count
    ++++0x70 = [32-bit] [Boolean] Trophy | Barrel Buster
    ++++0x74 = [32-bit] [Boolean] Trophy | Rocketeer
    ++++0x78 = [32-bit] [Boolean] Trophy | Greedy Worm
    """

    HASHMAP_CSTORYCARPETCAPERS = dword(0xde7b90)
    """
    [32-bit Pointer] Hashmap | C.Story.CarpetCapers
    +0x4
    ++0x1c = [32-bit] Completion Counter | Carpet Capers
    """

    HASHMAP_LOCKSTORYDESTRUCTANDSERVE = dword(0xde7b98)
    """
    [32-bit Pointer] Hashmap | Lock.Story.DestructAndServe
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | DestructAndServe
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_WXDLEVELCURRENT = dword(0xde7bd0)
    """
    [32-bit Pointer] Hashmap | WXD.Level.Current
    +0x4
    ++0x1c
    +++0x0 = [ASCII] Current Map
    """

    HASHMAP_LOCKTCHALLENGEJETPACK = dword(0xde7bec)
    """
    [32-bit Pointer] Hashmap | Lock.T.Challenge.JetPack
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Challenge.JetPack
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPHOLDUNTIL = dword(0xde7bf0)
    """
    [32-bit Pointer] Hashmap | Lock.Map.HoldUntil
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | HoldUntil
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHCOWBOYB = dword(0xde7c08)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Cowboy.B
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Cowboy.B (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHCOWBOYG = dword(0xde7c1c)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Cowboy.G
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Cowboy.G (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSPIRATE = dword(0xde7c54)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Pirate
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Pirate (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACERAYBAN2 = dword(0xde7ccc)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Rayban2
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Rayban2 (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATWIZARDGR = dword(0xde7d08)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Wizard.Gr
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Wizard.Gr
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSOUNDWIZARD = dword(0xde7d14)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.Wizard
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | Wizard
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_HUDCOUNTERVALUE = dword(0xde7d20)
    """
    [32-bit Pointer] Hashmap | HUD.Counter.Value
    +0x4
    ++0x1c = [32-bit] HUD Counter Value
    .. Counter displayed next to the timer in some missions or challenges
    .. eg. targets left in Sniper Rifle Challenge
    """

    HASHMAP_LOCKSCHEMEDARKSIDER = dword(0xde7d88)
    """
    [32-bit Pointer] Hashmap | Lock.Scheme.Darksider
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Game Styles | Darksider
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYWINDYWIZARD = dword(0xde7dd0)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.WindyWizard
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.WindyWizard
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPGHOSTHILL = dword(0xde7df0)
    """
    [32-bit Pointer] Hashmap | Lock.Map.GhostHill
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | GhostHill
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CCHALLENGEJETPACK = dword(0xde7fac)
    """
    [32-bit Pointer] Hashmap | C.Challenge.JetPack
    +0x4
    ++0x1c = [32-bit] Completion Counter | Jet Pack Challenge
    """

    HASHMAP_CCHALLENGESSHEEP = dword(0xde7fc0)
    """
    [32-bit Pointer] Hashmap | C.Challenge.SSheep
    +0x4
    ++0x1c = [32-bit] Completion Counter | Super Sheep Challenge
    """

    HASHMAP_FCSGAMEOVER = dword(0xde8008)
    """
    [32-bit Pointer] Hashmap | FCS.GameOver
    +0x4
    ++0x1c = [32-bit] [Boolean] Is Game Over
    """

    HASHMAP_LOCKSOUNDSCOTT = dword(0xde8050)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.Scott
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | Scott (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CCHALLENGESHOTGUN = dword(0xde80b8)
    """
    [32-bit Pointer] Hashmap | C.Challenge.Shotgun
    +0x4
    ++0x1c = [32-bit] Completion Counter | Shotgun Challenge
    """

    HASHMAP_LOCKWEAPONINFLATABLESCOUSER = dword(0xde80cc)
    """
    [32-bit Pointer] Hashmap | Lock.Weapon.InflatableScouser
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Weapons | InflatableScouser
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYCHUTETOVICTORY = dword(0xde8164)
    """
    [32-bit Pointer] Hashmap | C.Story.ChuteToVictory
    +0x4
    ++0x1c = [32-bit] Completion Counter | Chute To Victory
    """

    HASHMAP_ROUNDTIMEREMAINING = dword(0xde81ac)
    """
    [32-bit Pointer] Hashmap | RoundTimeRemaining
    +0x4
    ++0x1c = [32-bit] Round Time Remaining in milliseconds
    """

    HASHMAP_LOCKDEATHMATCH10 = dword(0xde8200)
    """
    [32-bit Pointer] Hashmap | Lock.Deathmatch.10
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Deathmatch | 10
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACEMATRIX = dword(0xde82a4)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Matrix
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Matrix (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATBASEBALLGY = dword(0xde8364)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Baseball.Gy
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Baseball.Gy (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYDOOMCANYON = dword(0xde8378)
    """
    [32-bit Pointer] Hashmap | Lock.Story.DoomCanyon
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | DoomCanyon
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_STORYSABOTEURS = dword(0xde840c)
    """
    [32-bit Pointer] Hashmap | Story.Saboteurs
    +0x4
    ++0x1c = [32-bit Pointer] Story Mission Definition | Building Site Saboteurs
    .. Refer to $0xde9818
    """

    HASHMAP_LOCKHATAMERICANFOOTBALLS = dword(0xde844c)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.AmericanFootball.S
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | AmericanFootball.S (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATAMERICANFOOTBALLY = dword(0xde8464)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.AmericanFootball.Y
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | AmericanFootball.Y (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CCHALLENGEICARUS = dword(0xde84cc)
    """
    [32-bit Pointer] Hashmap | C.Challenge.Icarus
    +0x4
    ++0x1c = [32-bit] Completion Counter | Icarus Potion Challenge
    """

    HASHMAP_DAMAGEDWORMID = dword(0xde84d4)
    """
    [32-bit Pointer] Hashmap | DamagedWorm.Id
    +0x4
    ++0x1c = [32-bit] ID of the last damaged worm
    """

    HASHMAP_LOCKFACE3D = dword(0xde8510)
    """
    [32-bit Pointer] Hashmap | Lock.Face.3D
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | 3D (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTCHALLENGEICARUS = dword(0xde854c)
    """
    [32-bit Pointer] Hashmap | Lock.T.Challenge.Icarus
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Challenge.Icarus
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATBASEBALLPE = dword(0xde8558)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Baseball.Pe
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Baseball.Pe (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_PERSISTSTATS = dword(0xde858c)
    """
    [32-bit Pointer] Hashmap | PersistStats
    +0x4
    ++0x1c = [32-bit Pointer] Persist Stats Container
    +++0x14 = [32-bit Pointer] Team Names Container
    ++++0x18 = [32-bit] Array Size
    ++++0x40 = [Dynamic Size] Array of Pointers to Team Names
    ++++|0x0 = [32-bit Pointer] Pointer to Team Name
    ++++|+0x0 = [ASCII] Team Name
    +++0x18 = [32-bit Pointer] Persist Stats
    ++++0x18 = [32-bit] Array Size
    ++++0x40 = [Dynamic Size] Array of Pointers to Team Stats
    ++++|0x0 = [32-bit Pointer] Team Stats Container
    ++++|+0x14 = [32-bit Pointer] Team Stats
    ...... Stats updates at the end of each round
    ++++|++0x40 = [32-bit] Damage Dealt
    ++++|++0x44 = [32-bit] Enemies Killed
    ++++|++0x48 = [32-bit] Allies Killed
    ++++|++0x4c = [32-bit] Barrels Destroyed
    ++++|++0x50 = [32-bit] Mines Triggered
    ++++|++0x54 = [32-bit] ?
    ++++|++0x58 = [32-bit] Times Attacked
    ++++|++0x5c = [32-bit] Times Attacked Without Missing
    ++++|++0x60 = [32-bit] ?
    ++++|++0x64 = [32-bit] ?
    ++++|++0x68 = [32-bit] Weapon Crates Collected
    ++++|++0x6c = [32-bit] Health Crates Collected
    ++++|++0x70 = [32-bit] Utility Crates Collected
    ++++|++0x74 = [32-bit] Special Crates Collected
    ++++|++0x78 = [32-bit] ?
    ++++|++0x7c = [32-bit] ?
    ++++|++0x80 = [32-bit] ?
    ++++|++0x84 = [32-bit] Jetpack Fuel Units Used
    ++++|++0x88 = [32-bit] Times Used Skip Go
    ++++|++0x8c = [32-bit] Time Survived (Seconds)
    ++++|++0x90 = [32-bit] Worms Killed by Animals
    ++++|++0x94 = [32-bit] Damage Dealt With Explosives
    ++++|++0x98 = [32-bit] Damage Dealt With Bazooka
    ++++|++0x9c = [32-bit] Damage Dealt With Grenades
    """

    HASHMAP_ROUNDSTATS = dword(0xde8598)
    """
    [32-bit Pointer] Hashmap | RoundStats
    +0x4
    ++0x1c = [32-bit Pointer] Round Stats Container
    +++0x1c = [32-bit Pointer] Round Stats
    ++++0x18 = [32-bit] Array Size (16)
    ++++0x40 = [16x4 bytes] Array of Pointers to Worm Stats
    ++++|0x0 = [32-bit Pointer] Worm Stats Container
    ++++|+0x14 = [32-bit Pointer] Worm Stats
    ++++|++0x40 = [32-bit] Damage Dealt
    ++++|++0x44 = [32-bit] Enemies Killed
    ++++|++0x48 = [32-bit] Allies Killed
    ++++|++0x4c = [32-bit] Barrels Destroyed
    ++++|++0x50 = [32-bit] Mines Triggered
    ++++|++0x54 = [32-bit] ?
    ++++|++0x58 = [32-bit] Times Attacked
    ++++|++0x5c = [32-bit] Times Attacked Without Missing
    ++++|++0x60 = [32-bit] ?
    ++++|++0x64 = [32-bit] ?
    ++++|++0x68 = [32-bit] Weapon Crates Collected
    ++++|++0x6c = [32-bit] Health Crates Collected
    ++++|++0x70 = [32-bit] Utility Crates Collected
    ++++|++0x74 = [32-bit] Special Crates Collected
    ++++|++0x78 = [32-bit] ?
    ++++|++0x7c = [32-bit] ?
    ++++|++0x80 = [32-bit] ?
    ++++|++0x84 = [32-bit] Jetpack Fuel Units Used
    ++++|++0x88 = [32-bit] Times Used Skip Go
    ++++|++0x8c = [32-bit] Time Survived (Seconds)
    ++++|++0x90 = [32-bit] Worms Killed by Animals
    ++++|++0x94 = [32-bit] Damage Dealt With Explosives
    ++++|++0x98 = [32-bit] Damage Dealt With Bazooka
    ++++|++0x9c = [32-bit] Damage Dealt With Grenades
    """

    HASHMAP_LOCKHATWIZARD = dword(0xde85d0)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Wizard
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Wizard
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYSTORMTHECASTLE = dword(0xde85d4)
    """
    [32-bit Pointer] Hashmap | C.Story.StormTheCastle
    +0x4
    ++0x1c = [32-bit] Completion Counter | Storm The Castle
    """

    HASHMAP_LOCKFACEXRAY = dword(0xde85e4)
    """
    [32-bit Pointer] Hashmap | Lock.Face.XRay
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | XRay
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSOUNDBLUESMAN = dword(0xde8638)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.BluesMan
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | BluesMan (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPTURKISHDELIGHTS = dword(0xde864c)
    """
    [32-bit Pointer] Hashmap | Lock.Map.TurkishDelights
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | TurkishDelights
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYDINERMIGHT = dword(0xde8710)
    """
    [32-bit Pointer] Hashmap | C.Story.DinerMight
    +0x4
    ++0x1c = [32-bit] Completion Counter | Diner Might
    """

    HASHMAP_CSTORYDESTRUCTANDSERVE = dword(0xde87d8)
    """
    [32-bit Pointer] Hashmap | C.Story.DestructAndServe
    +0x4
    ++0x1c = [32-bit] Completion Counter | Destruct And Serve
    """

    HASHMAP_LOCKSOUNDWISEWORM = dword(0xde8834)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.Wiseworm
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | Wiseworm (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYTURKISHDELIGHTS = dword(0xde884c)
    """
    [32-bit Pointer] Hashmap | C.Story.TurkishDelights
    +0x4
    ++0x1c = [32-bit] Completion Counter | Turkish Delights
    """

    HASHMAP_LOCKSCHEMESTANDARD = dword(0xde88d0)
    """
    [32-bit Pointer] Hashmap | Lock.Scheme.Standard
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Game Styles | Standard (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSCHEMEKITCHENSINK = dword(0xde88ec)
    """
    [32-bit Pointer] Hashmap | Lock.Scheme.KitchenSink
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Game Styles | KitchenSink
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPLANDWORMSFORGOT = dword(0xde8990)
    """
    [32-bit Pointer] Hashmap | Lock.Map.LandWormsForgot
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | LandWormsForgot
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATAFRO = dword(0xde89bc)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Afro
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Afro (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTDEATHMATCH1 = dword(0xde8a44)
    """
    [32-bit Pointer] Hashmap | Lock.T.Deathmatch.1
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Deathmatch.1
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSETPROFESSOR = dword(0xde8a48)
    """
    [32-bit Pointer] Hashmap | Lock.Set.Professor
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Character Sets | Professor
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTDEATHMATCH2 = dword(0xde8a4c)
    """
    [32-bit Pointer] Hashmap | Lock.T.Deathmatch.2
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Deathmatch.2
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTDEATHMATCH3 = dword(0xde8a50)
    """
    [32-bit Pointer] Hashmap | Lock.T.Deathmatch.3
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Deathmatch.3
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTDEATHMATCH4 = dword(0xde8a58)
    """
    [32-bit Pointer] Hashmap | Lock.T.Deathmatch.4
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Deathmatch.4
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTDEATHMATCH5 = dword(0xde8a5c)
    """
    [32-bit Pointer] Hashmap | Lock.T.Deathmatch.5
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Deathmatch.5
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTDEATHMATCH6 = dword(0xde8a60)
    """
    [32-bit Pointer] Hashmap | Lock.T.Deathmatch.6
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Deathmatch.6
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTDEATHMATCH7 = dword(0xde8a64)
    """
    [32-bit Pointer] Hashmap | Lock.T.Deathmatch.7
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Deathmatch.7
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTDEATHMATCH8 = dword(0xde8a68)
    """
    [32-bit Pointer] Hashmap | Lock.T.Deathmatch.8
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Deathmatch.8
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTDEATHMATCH9 = dword(0xde8a6c)
    """
    [32-bit Pointer] Hashmap | Lock.T.Deathmatch.9
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Deathmatch.9
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPGIBBONTAKE = dword(0xde8a94)
    """
    [32-bit Pointer] Hashmap | Lock.Map.GibbonTake
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | GibbonTake
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CDEATHMATCH1 = dword(0xde8ac4)
    """
    [32-bit Pointer] Hashmap | C.Deathmatch.1
    +0x4
    ++0x1c = [32-bit] Completion Counter | Deathmatch 1
    """

    HASHMAP_CDEATHMATCH2 = dword(0xde8ac8)
    """
    [32-bit Pointer] Hashmap | C.Deathmatch.2
    +0x4
    ++0x1c = [32-bit] Completion Counter | Deathmatch 2
    """

    HASHMAP_CDEATHMATCH3 = dword(0xde8acc)
    """
    [32-bit Pointer] Hashmap | C.Deathmatch.3
    +0x4
    ++0x1c = [32-bit] Completion Counter | Deathmatch 3
    """

    HASHMAP_CDEATHMATCH4 = dword(0xde8ad0)
    """
    [32-bit Pointer] Hashmap | C.Deathmatch.4
    +0x4
    ++0x1c = [32-bit] Completion Counter | Deathmatch 4
    """

    HASHMAP_CDEATHMATCH5 = dword(0xde8ad4)
    """
    [32-bit Pointer] Hashmap | C.Deathmatch.5
    +0x4
    ++0x1c = [32-bit] Completion Counter | Deathmatch 5
    """

    HASHMAP_CDEATHMATCH6 = dword(0xde8ad8)
    """
    [32-bit Pointer] Hashmap | C.Deathmatch.6
    +0x4
    ++0x1c = [32-bit] Completion Counter | Deathmatch 6
    """

    HASHMAP_CDEATHMATCH7 = dword(0xde8adc)
    """
    [32-bit Pointer] Hashmap | C.Deathmatch.7
    +0x4
    ++0x1c = [32-bit] Completion Counter | Deathmatch 7
    """

    HASHMAP_CDEATHMATCH8 = dword(0xde8ae0)
    """
    [32-bit Pointer] Hashmap | C.Deathmatch.8
    +0x4
    ++0x1c = [32-bit] Completion Counter | Deathmatch 8
    """

    HASHMAP_CDEATHMATCH9 = dword(0xde8ae4)
    """
    [32-bit Pointer] Hashmap | C.Deathmatch.9
    +0x4
    ++0x1c = [32-bit] Completion Counter | Deathmatch 9
    """

    HASHMAP_LOCKMAPNOROOMFORERROR = dword(0xde8b48)
    """
    [32-bit Pointer] Hashmap | Lock.Map.NoRoomForError
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | NoRoomForError
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYTINCANWALLY = dword(0xde8c24)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.TinCanWally
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.TinCanWally
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSKNIGHTGN = dword(0xde8cfc)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Knight.Gn
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Knight.Gn (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSCHEMEALLACTION = dword(0xde8db8)
    """
    [32-bit Pointer] Hashmap | Lock.Scheme.AllAction
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Game Styles | AllAction
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYBRIDGETHIEVES = dword(0xde8dcc)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.BridgeThieves
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.BridgeThieves
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYTRAITOROUSWATERS = dword(0xde8e0c)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.TraitorousWaters
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.TraitorousWaters
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATPIRATE = dword(0xde8f54)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Pirate
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Pirate (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSOUNDWHOOPSIE = dword(0xde8f94)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.Whoopsie
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | Whoopsie (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPJOUSTABOUTIT = dword(0xde8fd4)
    """
    [32-bit Pointer] Hashmap | Lock.Map.JoustAboutIt
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | JoustAboutIt
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTCHALLENGENAVIGATION = dword(0xde9038)
    """
    [32-bit Pointer] Hashmap | Lock.T.Challenge.Navigation
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Challenge.Navigation
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSOUNDCLASSIC = dword(0xde904c)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.Classic
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | Classic (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATCOWBOY = dword(0xde9064)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Cowboy
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Cowboy (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSPIRATEGN = dword(0xde90f8)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Pirate.Gn
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Pirate.Gn (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKCHALLENGEICARUS = dword(0xde910c)
    """
    [32-bit Pointer] Hashmap | Lock.Challenge.Icarus
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Challenge | Icarus
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPCHUTETOVICTORY = dword(0xde9164)
    """
    [32-bit Pointer] Hashmap | Lock.Map.ChuteToVictory
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | ChuteToVictory
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYTINCANWALLY = dword(0xde9168)
    """
    [32-bit Pointer] Hashmap | Lock.Story.TinCanWally
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | TinCanWally
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATCROWN = dword(0xde9178)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Crown
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Crown
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYTURKISHDELIGHTS = dword(0xde918c)
    """
    [32-bit Pointer] Hashmap | Lock.Story.TurkishDelights
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | TurkishDelights
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACENHSBL = dword(0xde91b0)
    """
    [32-bit Pointer] Hashmap | Lock.Face.NHS.Bl
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | NHS.Bl (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPTINCANWALLY = dword(0xde91e4)
    """
    [32-bit Pointer] Hashmap | Lock.Map.TinCanWally
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | TinCanWally
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATBASEBALL = dword(0xde91f0)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Baseball
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Baseball (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSPIRATEBK = dword(0xde922c)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Pirate.Bk
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Pirate.Bk (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATBLUESBROTHER = dword(0xde9288)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.BluesBrother
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | BluesBrother (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSWHITE = dword(0xde92d8)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.White
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | White (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPWINDYWIZARD = dword(0xde93d0)
    """
    [32-bit Pointer] Hashmap | Lock.Map.WindyWizard
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | WindyWizard
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSCHEMEHOLYGRAIL = dword(0xde93f4)
    """
    [32-bit Pointer] Hashmap | Lock.Scheme.HolyGrail
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Game Styles | HolyGrail
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYGIBBONTAKE = dword(0xde9454)
    """
    [32-bit Pointer] Hashmap | Lock.Story.GibbonTake
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | GibbonTake
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CCHALLENGESNIPERRIFLE = dword(0xde94d8)
    """
    [32-bit Pointer] Hashmap | C.Challenge.SniperRifle
    +0x4
    ++0x1c = [32-bit] Completion Counter | Sniper Rifle Challenge
    """

    HASHMAP_LOCKSOUNDARABIANTHIEF = dword(0xde9518)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.ArabianThief
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | ArabianThief
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTCHALLENGESNIPERRIFLE = dword(0xde9558)
    """
    [32-bit Pointer] Hashmap | Lock.T.Challenge.SniperRifle
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Challenge.SniperRifle
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_DAMAGETYPETAKEN = dword(0xde95bc)
    """
    [32-bit Pointer] Hashmap | DamageTypeTaken
    +0x4
    ++0x1c = [32-bit] Last type of damage taken
    .. 0x0 = Regular
    .. 0x1 = Fall Damage
    .. 0x2 = Cluster
    .. 0x3 = ?
    .. 0x4 = Custom Weapon
    .. 0x5 = ?
    .. 0x6 = Poison
    """

    HASHMAP_LOCKMAPROBINTHEHOOD = dword(0xde9658)
    """
    [32-bit Pointer] Hashmap | Lock.Map.RobInTheHood
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | RobInTheHood
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYCRATEESCAPE = dword(0xde96d4)
    """
    [32-bit Pointer] Hashmap | Lock.Story.CrateEscape
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | CrateEscape
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATPIGTAILS = dword(0xde978c)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Pigtails
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Pigtails (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_STORYDINERMIGHT = dword(0xde9818)
    """
    [32-bit Pointer] Hashmap | Story.DinerMight
    +0x4
    ++0x1c = [32-bit Pointer] Story Mission Definition | DinerMight
    +++0x14 = [32-bit] Time Bonus target in seconds
    +++0x1c = [32-bit] ?
    +++0x20 = [32-bit Pointer] Unlock ID
    +++0x24 = [32-bit] ?
    +++0x28 = [32-bit] ? (Seems to affect whether the mission is displayed or not in the chapter select)
    +++0x2c = [32-bit Pointer] Obj ID?
    +++0x30 = [32-bit Pointer] Map ID
    +++0x34 = [32-bit Pointer] Script ID
    +++0x38 = [32-bit Pointer] Mission Image Filename
    +++0x3c = [32-bit Pointer] Mission Description Text ID
    +++0x40 = [32-bit Pointer] Mission Name Text ID
    """

    HASHMAP_LOCKWEAPONHOLYHANDGRENADE = dword(0xde9858)
    """
    [32-bit Pointer] Hashmap | Lock.Weapon.HolyHandGrenade
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Weapons | HolyHandGrenade
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKAWARD0 = dword(0xde9880)
    """
    [32-bit Pointer] Hashmap | Lock.Award.0
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Trophy | Gold Damage
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    ... Value changes when unlocking the trophy but is not the actual flag used to
    ... display the trophy in the trophy cabinet, see $0xde7b8c
    """

    HASHMAP_LOCKAWARD1 = dword(0xde9884)
    """
    [32-bit Pointer] Hashmap | Lock.Award.1
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Trophy | 4 Bagger
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKAWARD2 = dword(0xde9888)
    """
    [32-bit Pointer] Hashmap | Lock.Award.2
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Trophy | Big Blast
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKAWARD3 = dword(0xde988c)
    """
    [32-bit Pointer] Hashmap | Lock.Award.3
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Trophy | Magic Bullet
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKAWARD4 = dword(0xde9890)
    """
    [32-bit Pointer] Hashmap | Lock.Award.4
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Trophy | The Beast Within
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKAWARD5 = dword(0xde9894)
    """
    [32-bit Pointer] Hashmap | Lock.Award.5
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Trophy | Silver Damage
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKAWARD6 = dword(0xde9898)
    """
    [32-bit Pointer] Hashmap | Lock.Award.6
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Trophy | 3 Bagger
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKAWARD7 = dword(0xde989c)
    """
    [32-bit Pointer] Hashmap | Lock.Award.7
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Trophy | Hot Foot
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKAWARD8 = dword(0xde98a0)
    """
    [32-bit Pointer] Hashmap | Lock.Award.8
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Trophy | Animal Lover
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKAWARD9 = dword(0xde98a4)
    """
    [32-bit Pointer] Hashmap | Lock.Award.9
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Trophy | Weapon Specialist
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKCHALLENGESHOTGUN = dword(0xde98fc)
    """
    [32-bit Pointer] Hashmap | Lock.Challenge.Shotgun
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Challenge | Shotgun
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSBONES = dword(0xde994c)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Bones
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Bones
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATHELMETKING = dword(0xde995c)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.HelmetKing
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | HelmetKing
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACEMONOCLE = dword(0xde9998)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Monocle
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Monocle (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYCHUTETOVICTORY = dword(0xde99a4)
    """
    [32-bit Pointer] Hashmap | Lock.Story.ChuteToVictory
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | ChuteToVictory
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPNICETOSIEGE = dword(0xde99d4)
    """
    [32-bit Pointer] Hashmap | Lock.Map.NiceToSiege
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | NiceToSiege
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_AUDIOVOLMUSIC = dword(0xde9a0c)
    """
    [32-bit Pointer] Hashmap | Audio.Vol.Music
    +0x4
    ++0x1c = [32-bit] [Float] Music Volume
    .. 0.0 = Muted
    .. 1.0 = Max
    """

    HASHMAP_TURNTIMEREMAINING = dword(0xde9a1c)
    """
    [32-bit Pointer] Hashmap | TurnTimeRemaining
    +0x4
    ++0x1c = [32-bit] Turn Time Remaining (milliseconds)
    """

    HASHMAP_LOCKMAPHIGHNOON = dword(0xde9a38)
    """
    [32-bit Pointer] Hashmap | Lock.Map.HighNoon
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | HighNoon
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYJOUSTABOUTIT = dword(0xde9ad0)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.JoustAboutIt
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.JoustAboutIt
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSCOWBOY = dword(0xde9b64)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Cowboy
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Cowboy (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYGHOSTHILL = dword(0xde9bb0)
    """
    [32-bit Pointer] Hashmap | Lock.Story.GhostHill
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | GhostHill
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYNICETOSIEGE = dword(0xde9c54)
    """
    [32-bit Pointer] Hashmap | C.Story.NiceToSiege
    +0x4
    ++0x1c = [32-bit] Completion Counter | Nice To Siege You
    """

    HASHMAP_WXFESHOPBALANCE = dword(0xde9c94)
    """
    [32-bit Pointer] Hashmap | WXFE.Shop.Balance
    +0x4
    ++0x1c = [32-bit] Coins
    """

    HASHMAP_LOCKSTORYESCAPE = dword(0xde9cd4)
    """
    [32-bit Pointer] Hashmap | Lock.Story.Escape
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | Escape
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPTRAITOROUSWATERS = dword(0xde9d90)
    """
    [32-bit Pointer] Hashmap | Lock.Map.TraitorousWaters
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | TraitorousWaters
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYTRAITOROUSWATERS = dword(0xde9d94)
    """
    [32-bit Pointer] Hashmap | C.Story.TraitorousWaters
    +0x4
    ++0x1c = [32-bit] Completion Counter | Traitorous Waters
    """

    HASHMAP_LOCKTSTORYDOOMCANYON = dword(0xde9db8)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.DoomCanyon
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.DoomCanyon
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSOUNDCOWBOY = dword(0xde9ea4)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.Cowboy
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | Cowboy (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPDINERMIGHT = dword(0xde9f10)
    """
    [32-bit Pointer] Hashmap | Lock.Map.DinerMight
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | DinerMight
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATREDBERET = dword(0xde9f50)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.RedBeret
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | RedBeret (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYLANDWORMSFORGOT = dword(0xde9f58)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.LandWormsForgot
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.LandWormsForgot
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSOUNDCAVEWORM = dword(0xde9ff4)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.CaveWorm
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | CaveWorm
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_WEAPONGRAPHICALLAUNCHLOCATION = dword(0xde9ff8)
    """
    [32-bit Pointer] Hashmap | Weapon.GraphicalLaunchLocation
    +0x4
    ++0x1c = [32-bit] [Float] Weapon.GraphicalLaunchLocation X
    .. Updates when the current active worm attacks with most weapons, including melee attacks, placing mines, dynamites or using ninja rope
    ++0x20 = [32-bit] [Float] Weapon.GraphicalLaunchLocation Y
    ++0x24 = [32-bit] [Float] Weapon.GraphicalLaunchLocation Z
    """

    HASHMAP_LOCKFACEPIRATE = dword(0xdea014)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Pirate
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Pirate (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYGHOSTHILL = dword(0xdea030)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.GhostHill
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.GhostHill
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATPIGTAILSBND = dword(0xdea098)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Pigtails.Bnd
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Pigtails.Bnd (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACENHSR = dword(0xdea188)
    """
    [32-bit Pointer] Hashmap | Lock.Face.NHS.R
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | NHS.R (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYWINDYWIZARD = dword(0xdea190)
    """
    [32-bit Pointer] Hashmap | Lock.Story.WindyWizard
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | WindyWizard
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACENHSW = dword(0xdea19c)
    """
    [32-bit Pointer] Hashmap | Lock.Face.NHS.W
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | NHS.W (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATROCKETMAN = dword(0xdea3f8)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.RocketMan
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | RocketMan (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPDOOMCANYON = dword(0xdea438)
    """
    [32-bit Pointer] Hashmap | Lock.Map.DoomCanyon
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | DoomCanyon
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYVALLEYOFDINOWORMS = dword(0xdea44c)
    """
    [32-bit Pointer] Hashmap | Lock.Story.ValleyOfDinoWorms
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | ValleyOfDinoWorms
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATFASHION = dword(0xdea478)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Fashion
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Fashion
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPCRATEESCAPE = dword(0xdea4a8)
    """
    [32-bit Pointer] Hashmap | Lock.Map.CrateEscape
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | CrateEscape
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYLANDWORMSFORGOT = dword(0xdea4ac)
    """
    [32-bit Pointer] Hashmap | C.Story.LandWormsForgot
    +0x4
    ++0x1c = [32-bit] Completion Counter | The Land That Worms Forgot
    """

    HASHMAP_LOCKMAPDESTRUCTANDSERVE = dword(0xdea4e8)
    """
    [32-bit Pointer] Hashmap | Lock.Map.DestructAndServe
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | DestructAndServe
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_DEADWORMID = dword(0xdea554)
    """
    [32-bit Pointer] Hashmap | DeadWorm.Id
    +0x4
    ++0x1c = [32-bit] ID of the last dead worm
    """

    HASHMAP_LOCKTSTORYHIGHNOON = dword(0xdea5f8)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.HighNoon
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.HighNoon
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CDEATHMATCH10 = dword(0xdea600)
    """
    [32-bit Pointer] Hashmap | C.Deathmatch.10
    +0x4
    ++0x1c = [32-bit] Completion Counter | Deathmatch 10
    """

    HASHMAP_LOCKHATWIZARDD = dword(0xdea650)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Wizard.D
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Wizard.D
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_GAMELOGICCURRENTSCRIPT = dword(0xdea658)
    """
    [32-bit Pointer] Hashmap | GameLogic.CurrentScript
    +0x4
    ++0x1c
    +++0x0 = [ASCII] Current Script Filename
    ... // Multiplayer
    ... "stdvs" = Standard/Homelands Multiplayer Game
    ... "stdvs,wormpot" = Standard/Homelands Multiplayer Game
    ... "Survivor" = Survivor Multiplayer Game
    ... "MultiplayerDestruction" = Destruction Multiplayer Game
    ... "StatueDefend" = Statue Defend Multiplayer Game
    ... // Tutorial
    ... "Tutorial1" = Worminkle University
    ... "Tutorial2" = Unsporting Behaviour
    ... "Tutorial3" = Mike's Secret Laboratory
    ... // Construction
    ... "DinerMight" = Diner Might
    ... "SneakyBridgeThieves" = Sneaky Bridge Thieves Inc.
    ... "BuildingSiteSaboteurs" = Building Site Saboteurs
    ... "TheCrateEscape" = The Crate Escape
    ... "DestructAndServe" = Destruct And Serve
    ... // Camelot
    ... "StormTheCastle" = Storm The Castle
    ... "TheWindyWizard" = The Windy Wizard
    ... "RobInTheHood" = Rob In The Hood
    ... "JoustAboutIt" = Joust About It
    ... "NiceToSiegeYou" = Nice To Siege You
    ... // Wild West
    ... "MineAllMine" = Mine All Mine
    ... "GhostHillGraveyard" = Ghost Hill Graveyard
    ... "TinCanWally" = Tin Can Wally
    ... "DoomCanyon" = Doom Canyon
    ... "HighNoonHiJinx" = High Noon Hijinx
    ... // Arabian
    ... "TurkishDelights" = Turkish Delights
    ... "NoRoomForError" = No Room For Error
    ... "CarpetCapers" = Carpet Capers
    ... "TraitorousWaters" = Traitorous Waters
    ... "GibbonTake" = Gibbon Take
    ... // Prehistoric
    ... "FastFoodDino" = Fast Food Dino
    ... "EscapeFromTreeRex" = Escape From Tree-Rex
    ... "ChuteToVictory" = Chute To Victory
    ... "TheLandThatWormsForgot" = The Land That Worms Forgot
    ... "ValleyOfTheDino" = Valley Of The Dino
    ... // Challenges
    ... "ChallengeSniper" = Sniper Rifle Challenge
    ... "ChallengeJetpack" = Jet Pack Challenge
    ... "ChallengeSheep" = Super Sheep Challenge
    ... "ChallengeRedBull" = Icarus Potion Challenge
    ... "ChallengeShotgun" = Shotgun Challenge
    ... "ChallengeAccuracy" = Accuracy Challenge
    ... "ChallengeNavigation" = Navigation Challenge
    ... "ChallengeCrate" = Crate Collect Challenge
    ... // Deathmatches
    ... "DeathMatch1" = Deathmatch 1
    ... "DeathMatch2" = Deathmatch 2
    ... "DeathMatch3" = Deathmatch 3
    ... "DeathMatch4" = Deathmatch 4
    ... "DeathMatch5" = Deathmatch 5
    ... "DeathMatch6" = Deathmatch 6
    ... "DeathMatch7" = Deathmatch 7
    ... "DeathMatch8" = Deathmatch 8
    ... "DeathMatch9" = Deathmatch 9
    ... "DeathMatch10" = Deathmatch 10
    """

    HASHMAP_LOCKHATWIZARDR = dword(0xdea688)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Wizard.R
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Wizard.R
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPMINEALLMINE = dword(0xdea694)
    """
    [32-bit Pointer] Hashmap | Lock.Map.MineAllMine
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | MineAllMine
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATUSMARINE = dword(0xdea6d8)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.USMarine
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | USMarine (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATBUNNY = dword(0xdea764)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Bunny
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Bunny (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKDEATHMATCH1 = dword(0xdea7c4)
    """
    [32-bit Pointer] Hashmap | Lock.Deathmatch.1
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Deathmatch | 1
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKDEATHMATCH2 = dword(0xdea7c8)
    """
    [32-bit Pointer] Hashmap | Lock.Deathmatch.2
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Deathmatch | 2
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKDEATHMATCH3 = dword(0xdea7cc)
    """
    [32-bit Pointer] Hashmap | Lock.Deathmatch.3
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Deathmatch | 3
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKDEATHMATCH4 = dword(0xdea7d4)
    """
    [32-bit Pointer] Hashmap | Lock.Deathmatch.4
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Deathmatch | 4
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKDEATHMATCH5 = dword(0xdea7d8)
    """
    [32-bit Pointer] Hashmap | Lock.Deathmatch.5
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Deathmatch | 5
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKDEATHMATCH6 = dword(0xdea7dc)
    """
    [32-bit Pointer] Hashmap | Lock.Deathmatch.6
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Deathmatch | 6
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKDEATHMATCH7 = dword(0xdea7e0)
    """
    [32-bit Pointer] Hashmap | Lock.Deathmatch.7
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Deathmatch | 7
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKDEATHMATCH8 = dword(0xdea7e4)
    """
    [32-bit Pointer] Hashmap | Lock.Deathmatch.8
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Deathmatch | 8
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKDEATHMATCH9 = dword(0xdea7e8)
    """
    [32-bit Pointer] Hashmap | Lock.Deathmatch.9
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Deathmatch | 9
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTCHALLENGESHOTGUN = dword(0xdea978)
    """
    [32-bit Pointer] Hashmap | Lock.T.Challenge.Shotgun
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Challenge.Shotgun
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATWW1 = dword(0xdeaac4)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.WW1
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | WW1 (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATWW2 = dword(0xdeaac8)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.WW2
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | WW2 (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATCOWBOYBK = dword(0xdeabec)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Cowboy.Bk
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Cowboy.Bk (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYVALLEYOFDINOWORMS = dword(0xdeac0c)
    """
    [32-bit Pointer] Hashmap | C.Story.ValleyOfDinoWorms
    +0x4
    ++0x1c = [32-bit] Completion Counter | Valley Of The Dinoworms
    """

    HASHMAP_LOCKSOUNDKNIGHT = dword(0xdeac50)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.Knight
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | Knight
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSCHEMEMEGAPOWER = dword(0xdeacc8)
    """
    [32-bit Pointer] Hashmap | Lock.Scheme.MegaPower
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Game Styles | MegaPower
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATPIGTAILSR = dword(0xdead48)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Pigtails.R
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Pigtails.R (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYDESTRUCTANDSERVE = dword(0xdead54)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.DestructAndServe
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.DestructAndServe
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYWINDYWIZARD = dword(0xdead58)
    """
    [32-bit Pointer] Hashmap | C.Story.WindyWizard
    +0x4
    ++0x1c = [32-bit] Completion Counter | The Windy Wizard
    """

    HASHMAP_LOCKHANDSWHITEY = dword(0xdead64)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.White.Y
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | White.Y (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSWHITED = dword(0xdead90)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.White.D
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | White.D (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSCHEMEPRO = dword(0xdeadbc)
    """
    [32-bit Pointer] Hashmap | Lock.Scheme.Pro
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Game Styles | Pro (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPBRIDGETHIEVES = dword(0xdeae0c)
    """
    [32-bit Pointer] Hashmap | Lock.Map.BridgeThieves
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | BridgeThieves
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATPOLICE = dword(0xdeaf14)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Police
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Police (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYSABOTEURS = dword(0xdeb00c)
    """
    [32-bit Pointer] Hashmap | C.Story.Saboteurs
    +0x4
    ++0x1c = [32-bit] Completion Counter | Building Site Saboteurs
    """

    HASHMAP_LOCKTASHSCOTT = dword(0xdeb090)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Scott
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Scott (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKWEAPONSNIPERRIFLE = dword(0xdeb0d4)
    """
    [32-bit Pointer] Hashmap | Lock.Weapon.SniperRifle
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Weapons | SniperRifle
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSSPACESUITP = dword(0xdeb1c0)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Spacesuit.P
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Spacesuit.P (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSSPACESUITB = dword(0xdeb208)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Spacesuit.B
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Spacesuit.B (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYSTORMTHECASTLE = dword(0xdeb214)
    """
    [32-bit Pointer] Hashmap | Lock.Story.StormTheCastle
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | StormTheCastle
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSSPACESUITG = dword(0xdeb21c)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Spacesuit.G
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Spacesuit.G (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACEELVISR = dword(0xdeb28c)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Elvis.R
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Elvis.R
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACEELVISS = dword(0xdeb290)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Elvis.S
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Elvis.S
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACEELVIS = dword(0xdeb2cc)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Elvis
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Elvis
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHVIKING = dword(0xdeb2dc)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Viking
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Viking (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYCRATEESCAPE = dword(0xdeb4a4)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.CrateEscape
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.CrateEscape
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSOUNDASTRONAUT = dword(0xdeb594)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.Astronaut
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | Astronaut (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSETHORROR = dword(0xdeb65c)
    """
    [32-bit Pointer] Hashmap | Lock.Set.Horror
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Character Sets | Horror
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYFASTFOODDINO = dword(0xdeb6bc)
    """
    [32-bit Pointer] Hashmap | C.Story.FastFoodDino
    +0x4
    ++0x1c = [32-bit] Completion Counter | Fast Food Dino
    """

    HASHMAP_LOCKHANDSPUNKGN = dword(0xdeb6f8)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Punk.Gn
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Punk.Gn
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSRINGED = dword(0xdeb790)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Ringed
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Ringed
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHAFRO = dword(0xdeb7bc)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Afro
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Afro (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPESCAPE = dword(0xdeb858)
    """
    [32-bit Pointer] Hashmap | Lock.Map.Escape
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | Escape
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATSPACESUITBL = dword(0xdeb9f0)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Spacesuit.Bl
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Spacesuit.Bl (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_STORYBRIDGETHIEVES = dword(0xdeba0c)
    """
    [32-bit Pointer] Hashmap | Story.BridgeThieves
    +0x4
    ++0x1c = [32-bit Pointer] Story Mission Definition | Sneaky Bridge Thieves Inc.
    .. Refer to $0xde9818
    """

    HASHMAP_LOCKFACEELVISBK = dword(0xdeba6c)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Elvis.Bk
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Elvis.Bk
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPTRAININGGROUNDS = dword(0xdeba8c)
    """
    [32-bit Pointer] Hashmap | Lock.Map.TrainingGrounds
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | TrainingGrounds
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATAMERICANFOOTBALLBL = dword(0xdebaf4)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.AmericanFootball.Bl
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | AmericanFootball.Bl (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHSMALLBR = dword(0xdebb48)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Small.Br
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Small.Br (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATSPACESUITGY = dword(0xdebb68)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Spacesuit.Gy
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Spacesuit.Gy (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATBASEBALLC = dword(0xdebbd0)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Baseball.C
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Baseball.C (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATBASEBALLP = dword(0xdebc0c)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Baseball.P
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Baseball.P (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATBASEBALLR = dword(0xdebc14)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Baseball.R
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Baseball.R (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHCURLYB = dword(0xdebc48)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Curly.B
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Curly.B (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHCURLYG = dword(0xdebc5c)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Curly.G
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Curly.G (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_SHOTPOWER = dword(0xdebc88)
    """
    [32-bit Pointer] Hashmap | ShotPower
    +0x4
    ++0x1c = [32-bit] [Float] Shot Power
    .. 0.0 = Min
    .. 1.0 = Max
    .. Resets to 0.0 when selecting a weapon that can be charged
    """

    HASHMAP_LOCKSTORYBRIDGETHIEVES = dword(0xdebc8c)
    """
    [32-bit Pointer] Hashmap | Lock.Story.BridgeThieves
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | BridgeThieves
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHCURLYR = dword(0xdebc90)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Curly.R
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Curly.R (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYHIGHNOON = dword(0xdebd3c)
    """
    [32-bit Pointer] Hashmap | C.Story.HighNoon
    +0x4
    ++0x1c = [32-bit] Completion Counter | High Noon Hijinx
    """

    HASHMAP_LOCKTASHSMALLR = dword(0xdebd48)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Small.R
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Small.R (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHSMALLW = dword(0xdebd5c)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Small.W
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Small.W (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHCOWBOY = dword(0xdebd64)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Cowboy
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Cowboy (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYBRIDGETHIEVES = dword(0xdebd8c)
    """
    [32-bit Pointer] Hashmap | C.Story.BridgeThieves
    +0x4
    ++0x1c = [32-bit] Completion Counter | Sneaky Bridge Thieves
    """

    HASHMAP_AUDIOVOLSPEECH = dword(0xdebda0)
    """
    [32-bit Pointer] Hashmap | Audio.Vol.Speech
    +0x4
    ++0x1c = [32-bit] [Float] Speech Volume
    .. 0.0 = Muted
    .. 1.0 = Max
    """

    HASHMAP_LOCKFACESTARP = dword(0xdebdc0)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Star.P
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Star.P (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACESTARZ = dword(0xdebde8)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Star.Z
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Star.Z (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKCHALLENGESSHEEP = dword(0xdebe00)
    """
    [32-bit Pointer] Hashmap | Lock.Challenge.SSheep
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Challenge | SSheep
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACESTARL = dword(0xdebe30)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Star.L
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Star.L (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSCHEMESTRATEGY = dword(0xdebe64)
    """
    [32-bit Pointer] Hashmap | Lock.Scheme.Strategy
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Game Styles | Strategy
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_GIRDERTOTALNUMBERPLACED = dword(0xdebe94)
    """
    [32-bit Pointer] Hashmap | Girder.TotalNumberPlaced
    +0x4
    ++0x1c = [32-bit] Total number of Girders placed this game
    """

    HASHMAP_LOCKCHALLENGEJETPACK = dword(0xdebf6c)
    """
    [32-bit Pointer] Hashmap | Lock.Challenge.JetPack
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Challenge | JetPack
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_ACTIVEWORMINDEX = dword(0xdebfe0)
    """
    [32-bit Pointer] Hashmap | ActiveWormIndex
    +0x4
    ++0x1c = [32-bit] Active Worm Index
    .. 0x0-0xf = Worm Index
    .. 0xffffffff = None
    .. Multiply by 4 to get the correct worm array offset
    +++0x989d28 = [32-bit Pointer] Worm Data Instance
    ++++0x4
    +++++0x1c = [32-bit Pointer] WormDataContainer
    ..... Refer to $0x989d28
    +++0x989d68 = [32-bit Pointer] Worm Inventory Instance
    ++++0x4
    +++++0x1c = [32-bit Pointer] InventoryContainer
    ..... Refer to $0x989d68
    """

    HASHMAP_STORYCRATEESCAPE = dword(0xdec01c)
    """
    [32-bit Pointer] Hashmap | Story.CrateEscape
    +0x4
    ++0x1c = [32-bit Pointer] Story Mission Definition | The Crate Escape
    .. Refer to $0xde9818
    """

    HASHMAP_FECURRENTMENU = dword(0xdec098)
    """
    [32-bit Pointer] Hashmap | FE.CurrentMenu
    +0x4
    ++0x1c = [32-bit Pointer] Current Menu
    +++0x0 = [ASCII] Menu ID String
    ... "" = Not in a menu
    ... "WXFE.Boot" = Memory Card Loading Menu
    ... "WXFE.MainMenu" = Main Menu
    ... "WXFE.Tutorial" = Tutorial Menu
    ... "WXFE.Story" = Story Menu
    ... "WXFE.CreateAGame" = Standard/Homelands Multiplayer Menu
    ... "WXFE.CreateAGameDest" = Destruction Multiplayer Menu
    ... "WXFE.CreateAGameSD" = Statue Defend/Survivor Multiplayer Menu
    ... "WXFE.Wormpot" = Wormpot Menu
    ... "WXFE.Customise" = Customise Menu
    ... "WXFE.TeamOptions" = Team Create/Edit Menu
    ... "WXFE.WeaponFactory1" = Weapon Factory Menu
    ... "WXFE.SchemeBuilderBase" = Game Style Create/Edit Menu
    ... "WXFE.Challenges" = Challenges Menu
    ... "WXFE.TrophyCabinet" = Trophy Cabinet Menu
    ... "WXFE.ItemShop" = Item Shop Menu
    ... "WXFE.Options" = Options Menu
    ... "WXFE.ControlOptions" = Control Options Menu
    ... "WXFE.SoundAndVideo" = Sound And Video Menu
    ... "WXFE.CenterScreen" = Center Screen Menu
    ... "WXFE.ChangingLanguage" = Changing Language Menu
    ... "WXFE.Credits" = Credits Menu
    ... "WXFE.PreStart" = Starting Game Menu (Transition before loading screen)
    ... "WXFE.WinTutorial" = Tutorial Complete Menu
    ... "WXFE.WinMission" = Mission Complete Menu
    ... "WXFE.WinChallenge" = Challenge Complete Menu
    ... "WXFE.WinRound" = Multiplayer Round Results Menu
    ... "WXFE.PreRound" = Multiplayer Next Round Ready Menu
    ... "WXFE.WinMatch" = Multiplayer Match Results Menu
    ... "WXFE.WinAward" = Trophy Awarded Menu
    ... "WXFE.EasterEggFound" = Easter Egg Found Menu
    """

    HASHMAP_LOCKMAPRESUBMISSION = dword(0xdec0f8)
    """
    [32-bit Pointer] Hashmap | Lock.Map.ReSubmission
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | ReSubmission
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSOUNDBUILDER = dword(0xdec108)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.Builder
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | Builder
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPTOPSECRET = dword(0xdec114)
    """
    [32-bit Pointer] Hashmap | Lock.Map.TopSecret
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | TopSecret
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACESTAR = dword(0xdec1c8)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Star
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Star (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATVIKING = dword(0xdec3dc)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Viking
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Viking (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYGHOSTHILL = dword(0xdec3f0)
    """
    [32-bit Pointer] Hashmap | C.Story.GhostHill
    +0x4
    ++0x1c = [32-bit] Completion Counter | Ghost Hill Graveyard
    """

    HASHMAP_WXDCURRENTTUTORIAL = dword(0xdec434)
    """
    [32-bit Pointer] Hashmap | WXD.CurrentTutorial
    +0x4
    ++0x1c = [32-bit] Current Tutorial or Challenge selected
    .. // Tutorials
    .. 0x0 = Worminkle University
    .. 0x1 = Unsporting Behaviour
    .. 0x2 = Mike's Secret Laboratory
    .. // Challenges
    .. 0x0 = Sniper Rifle Challenge
    .. 0x1 = Jet Pack Challenge
    .. 0x2 = Super Sheep Challenge
    .. 0x3 = Icarus Potion Challenge
    .. 0x4 = Shotgun Challenge
    .. 0x5 = Accuracy Challenge
    .. 0x6 = Navigation Challenge
    .. 0x7 = Crate Collect Challenge
    .. 0x8 = Deathmatch 1
    .. 0x9 = Deathmatch 2
    .. 0xa = Deathmatch 3
    .. 0xb = Deathmatch 4
    .. 0xc = Deathmatch 5
    .. 0xd = Deathmatch 6
    .. 0xe = Deathmatch 7
    .. 0xf = Deathmatch 8
    .. 0x10 = Deathmatch 9
    .. 0x11 = Deathmatch 10
    """

    HASHMAP_LOCKTSTORYESCAPE = dword(0xdec454)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.Escape
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.Escape
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSCHEMEBNG = dword(0xdec59c)
    """
    [32-bit Pointer] Hashmap | Lock.Scheme.Bng
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Game Styles | Bng (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSPIRATEW = dword(0xdec61c)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Pirate.W
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Pirate.W (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTCHALLENGESSHEEP = dword(0xdec640)
    """
    [32-bit Pointer] Hashmap | Lock.T.Challenge.SSheep
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Challenge.SSheep
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTUTORIAL1 = dword(0xdec784)
    """
    [32-bit Pointer] Hashmap | Lock.Tutorial1
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Tutorial1 | 
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTUTORIAL2 = dword(0xdec788)
    """
    [32-bit Pointer] Hashmap | Lock.Tutorial2
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Tutorial2 | 
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTUTORIAL3 = dword(0xdec78c)
    """
    [32-bit Pointer] Hashmap | Lock.Tutorial3
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Tutorial3 | 
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACERAYBAN = dword(0xdec7f8)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Rayban
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Rayban (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACEXRAYP = dword(0xdec8c0)
    """
    [32-bit Pointer] Hashmap | Lock.Face.XRay.P
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | XRay.P
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACEXRAYS = dword(0xdec8cc)
    """
    [32-bit Pointer] Hashmap | Lock.Face.XRay.S
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | XRay.S
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACEXRAYY = dword(0xdec8e4)
    """
    [32-bit Pointer] Hashmap | Lock.Face.XRay.Y
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | XRay.Y
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CCHALLENGEACCURACY = dword(0xdec924)
    """
    [32-bit Pointer] Hashmap | C.Challenge.Accuracy
    +0x4
    ++0x1c = [32-bit] Completion Counter | Accuracy Challenge
    """

    HASHMAP_LOCKCHALLENGENAVIGATION = dword(0xdec938)
    """
    [32-bit Pointer] Hashmap | Lock.Challenge.Navigation
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Challenge | Navigation
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYMINEALLMINE = dword(0xdec958)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.MineAllMine
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.MineAllMine
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSOUNDMEME = dword(0xdec9d8)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.Meme
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | Meme
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSCHEMEMYSTERY = dword(0xdeca64)
    """
    [32-bit Pointer] Hashmap | Lock.Scheme.Mystery
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Game Styles | Mystery
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATSPACESUITP = dword(0xdecb00)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Spacesuit.P
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Spacesuit.P (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSSPACESUIT = dword(0xdecb90)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Spacesuit
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Spacesuit (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSWHITEBR = dword(0xdecc88)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.White.Br
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | White.Br (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPCARPETCAPERS = dword(0xdecd0c)
    """
    [32-bit Pointer] Hashmap | Lock.Map.CarpetCapers
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | CarpetCapers
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYROBINTHEHOOD = dword(0xdeced0)
    """
    [32-bit Pointer] Hashmap | C.Story.RobInTheHood
    +0x4
    ++0x1c = [32-bit] Completion Counter | Rob in the Hood
    """

    HASHMAP_LOCKHATQUEENOFSHEBA = dword(0xded084)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.QueenOfSheba
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | QueenOfSheba
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSCOWBOYBK = dword(0xded0ac)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Cowboy.Bk
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Cowboy.Bk (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSOUNDGANGSTER = dword(0xded0c8)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.Gangster
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | Gangster (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSOUNDDISCO = dword(0xded0fc)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.Disco
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | Disco (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATBUILDER = dword(0xded188)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Builder
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Builder
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYTRAITOROUSWATERS = dword(0xded1cc)
    """
    [32-bit Pointer] Hashmap | Lock.Story.TraitorousWaters
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | TraitorousWaters
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSFUMANCHU = dword(0xded218)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.FuManChu
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | FuManChu
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYMINEALLMINE = dword(0xded21c)
    """
    [32-bit Pointer] Hashmap | Lock.Story.MineAllMine
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | MineAllMine
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYGIBBONTAKE = dword(0xded220)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.GibbonTake
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.GibbonTake
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATPUNKBL = dword(0xded270)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Punk.Bl
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Punk.Bl
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATPUNKGR = dword(0xded2cc)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Punk.Gr
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Punk.Gr
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LEVELDETAILSNAME = dword(0xded2e0)
    """
    [32-bit Pointer] Hashmap | LevelDetailsName
    +0x4
    ++0x1c
    +++0x0 = [ASCII] Selected Level Name
    ... // Tutorial
    ... "Tutorial.1" = Worminkle University
    ... "Tutorial.2" = Unsporting Behaviour
    ... "Tutorial.3" = Mike's Secret Laboratory
    ... // Construction
    ... "Story.DinerMight" = Diner Might
    ... "Story.BridgeThieves" = Sneaky Bridge Thieves Inc.
    ... "Story.Saboteurs" = Building Site Saboteurs
    ... "Story.CrateEscape" = The Crate Escape
    ... "Story.DestructAndServe" = Destruct And Serve
    ... // Camelot
    ... "Story.StormTheCastle" = Storm The Castle
    ... "Story.WindyWizard" = The Windy Wizard
    ... "Story.RobInTheHood" = Rob In The Hood
    ... "Story.JoustAboutIt" = Joust About It
    ... "Story.NiceToSiege" = Nice To Siege You
    ... // Wild West
    ... "Story.MineAllMine" = Mine All Mine
    ... "Story.GhostHill" = Ghost Hill Graveyard
    ... "Story.TinCanWally" = Tin Can Wally
    ... "Story.DoomCanyon" = Doom Canyon
    ... "Story.HighNoon" = High Noon Hijinx
    ... // Arabian
    ... "Story.TurkishDelights" = Turkish Delights
    ... "Story.NoRoomForError" = No Room For Error
    ... "Story.CarpetCapers" = Carpet Capers
    ... "Story.TraitorousWaters" = Traitorous Waters
    ... "Story.GibbonTake" = Gibbon Take
    ... // Prehistoric
    ... "Story.FastFoodDino" = Fast Food Dino
    ... "Story.Escape" = Escape From Tree-Rex
    ... "Story.ChuteToVictory" = Chute To Victory
    ... "Story.LandWormsForgot" = The Land That Worms Forgot
    ... "Story.ValleyOfDinoWorms" = Valley Of The Dinoworms
    ... // Challenges
    ... "Challenge.SniperRifle" = Sniper Rifle Challenge
    ... "Challenge.JetPack" = Jet Pack Challenge
    ... "Challenge.SSheep" = Super Sheep Challenge
    ... "Challenge.Icarus" = Icarus Potion Challenge
    ... "Challenge.Shotgun" = Shotgun Challenge
    ... "Challenge.Accuracy" = Accuracy Challenge
    ... "Challenge.Navigation" = Navigation Challenge
    ... "Challenge.CrateCollect" = Crate Collect Challenge
    ... // Deathmatches
    ... "Deathmatch.1" = Deathmatch 1
    ... "Deathmatch.2" = Deathmatch 2
    ... "Deathmatch.3" = Deathmatch 3
    ... "Deathmatch.4" = Deathmatch 4
    ... "Deathmatch.5" = Deathmatch 5
    ... "Deathmatch.6" = Deathmatch 6
    ... "Deathmatch.7" = Deathmatch 7
    ... "Deathmatch.8" = Deathmatch 8
    ... "Deathmatch.9" = Deathmatch 9
    ... "Deathmatch.10" = Deathmatch 10
    """

    HASHMAP_CSTORYDOOMCANYON = dword(0xded338)
    """
    [32-bit Pointer] Hashmap | C.Story.DoomCanyon
    +0x4
    ++0x1c = [32-bit] Completion Counter | Doom Canyon
    """

    HASHMAP_CSTORYJOUSTABOUTIT = dword(0xded350)
    """
    [32-bit Pointer] Hashmap | C.Story.JoustAboutIt
    +0x4
    ++0x1c = [32-bit] Completion Counter | Joust About It
    """

    HASHMAP_TRIGGERINDEX = dword(0xded360)
    """
    [32-bit Pointer] Hashmap | Trigger.Index
    +0x4
    ++0x1c = [32-bit] Last Triggered Index
    .. 0xffffffff = Default Value
    """

    HASHMAP_LOCKCHALLENGECRATECOLLECT = dword(0xded450)
    """
    [32-bit Pointer] Hashmap | Lock.Challenge.CrateCollect
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Challenge | CrateCollect
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYDINERMIGHT = dword(0xded4d0)
    """
    [32-bit Pointer] Hashmap | Lock.Story.DinerMight
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | DinerMight
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSCHEMESHOPPING = dword(0xded59c)
    """
    [32-bit Pointer] Hashmap | Lock.Scheme.Shopping
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Game Styles | Shopping
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPSTORMTHECASTLE = dword(0xded5d4)
    """
    [32-bit Pointer] Hashmap | Lock.Map.StormTheCastle
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | StormTheCastle
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATBISHOP = dword(0xded640)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Bishop
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Bishop (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATCOWBOY2 = dword(0xded688)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Cowboy2
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Cowboy2
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CCHALLENGECRATECOLLECT = dword(0xded690)
    """
    [32-bit Pointer] Hashmap | C.Challenge.CrateCollect
    +0x4
    ++0x1c = [32-bit] Completion Counter | Crate Collect Challenge
    """

    HASHMAP_LOCKHATSCOTTISH = dword(0xded760)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Scottish
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Scottish (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSKNIGHT = dword(0xded790)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Knight
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Knight (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATPREHISTORIC = dword(0xded80c)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Prehistoric
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Prehistoric
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_MATCHSTATS = dword(0xded81c)
    """
    [32-bit Pointer] Hashmap | MatchStats
    +0x4
    ++0x1c = [32-bit Pointer] Match Stats Container
    +++0x1c = [32-bit Pointer] Match Stats
    ++++0x18 = [32-bit] Array Size (16)
    ++++0x40 = [16x4 bytes] Array of Pointers to Worm Stats
    ++++|0x0 = [32-bit Pointer] Worm Stats Container
    ++++|+0x14 = [32-bit Pointer] Worm Stats
    ...... Stats updates at the end of each round
    ...... Resets on new match
    ++++|++0x40 = [32-bit] Damage Dealt
    ++++|++0x44 = [32-bit] Enemies Killed
    ++++|++0x48 = [32-bit] Allies Killed
    ++++|++0x4c = [32-bit] Barrels Destroyed
    ++++|++0x50 = [32-bit] Mines Triggered
    ++++|++0x54 = [32-bit] ?
    ++++|++0x58 = [32-bit] Times Attacked
    ++++|++0x5c = [32-bit] Times Attacked Without Missing
    ++++|++0x60 = [32-bit] ?
    ++++|++0x64 = [32-bit] ?
    ++++|++0x68 = [32-bit] Weapon Crates Collected
    ++++|++0x6c = [32-bit] Health Crates Collected
    ++++|++0x70 = [32-bit] Utility Crates Collected
    ++++|++0x74 = [32-bit] Special Crates Collected
    ++++|++0x78 = [32-bit] ?
    ++++|++0x7c = [32-bit] ?
    ++++|++0x80 = [32-bit] ?
    ++++|++0x84 = [32-bit] Jetpack Fuel Units Used
    ++++|++0x88 = [32-bit] Times Used Skip Go
    ++++|++0x8c = [32-bit] Time Survived (Seconds)
    ++++|++0x90 = [32-bit] Worms Killed by Animals
    ++++|++0x94 = [32-bit] Damage Dealt With Explosives
    ++++|++0x98 = [32-bit] Damage Dealt With Bazooka
    ++++|++0x9c = [32-bit] Damage Dealt With Grenades
    """

    HASHMAP_LOCKHATAMERICANFOOTBALL = dword(0xded870)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.AmericanFootball
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | AmericanFootball (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKCHALLENGESNIPERRIFLE = dword(0xded8d8)
    """
    [32-bit Pointer] Hashmap | Lock.Challenge.SniperRifle
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Challenge | SniperRifle
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHVIKINGBK = dword(0xded92c)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Viking.Bk
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Viking.Bk (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSOUNDSCOUSER = dword(0xded9c8)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.Scouser
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | Scouser (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CURRENTTEAMINDEX = dword(0xdedaa0)
    """
    [32-bit Pointer] Hashmap | CurrentTeamIndex
    +0x4
    ++0x1c = [32-bit] Current Team Index
    .. 0x0-0x3 = Team Index
    .. 0xffffffff = None
    .. Multiply by 4 to get the correct team array offset
    +++0x989de8 = [32-bit Pointer] Team Data Instance
    ++++0x4
    +++++0x1c = [32-bit Pointer] TeamDataContainer
    ..... Refer to $0x989de8
    """

    HASHMAP_WXDCOINSAWARDED = dword(0xdedb90)
    """
    [32-bit Pointer] Hashmap | WXD.CoinsAwarded
    +0x4
    ++0x1c = [32-bit] Coins awarded at the end of a match
    """

    HASHMAP_LOCKTASHVIKINGR = dword(0xdedbc8)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Viking.R
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Viking.R (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYESCAPE = dword(0xdedbd4)
    """
    [32-bit Pointer] Hashmap | C.Story.Escape
    +0x4
    ++0x1c = [32-bit] Completion Counter | Escape From Tree-Rex
    """

    HASHMAP_LOCKSOUNDBOBBY = dword(0xdedbe8)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.Bobby
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | Bobby (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHVIKINGG = dword(0xdedc1c)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Viking.G
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Viking.G (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATCHINESE = dword(0xdedc54)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Chinese
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Chinese (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_AUDIOVOLSFX = dword(0xdedc60)
    """
    [32-bit Pointer] Hashmap | Audio.Vol.Sfx
    +0x4
    ++0x1c = [32-bit] [Float] Effects Volume
    .. 0.0 = Muted
    .. 1.0 = Max
    """

    HASHMAP_LOCKSTORYJOUSTABOUTIT = dword(0xdedd50)
    """
    [32-bit Pointer] Hashmap | Lock.Story.JoustAboutIt
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | JoustAboutIt
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYCARPETCAPERS = dword(0xdedd90)
    """
    [32-bit Pointer] Hashmap | Lock.Story.CarpetCapers
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | CarpetCapers
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATPUNK = dword(0xdeddac)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Punk
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Punk
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSKNIGHTW = dword(0xdededc)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Knight.W
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Knight.W (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATARABIAN = dword(0xdedef8)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Arabian
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Arabian
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSKNIGHTG = dword(0xdedf1c)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Knight.G
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Knight.G (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKCHALLENGEACCURACY = dword(0xdedf24)
    """
    [32-bit Pointer] Hashmap | Lock.Challenge.Accuracy
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Challenge | Accuracy
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATPIGTAILSBL = dword(0xdedf30)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Pigtails.Bl
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Pigtails.Bl (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPFASTFOODDINO = dword(0xdedf3c)
    """
    [32-bit Pointer] Hashmap | Lock.Map.FastFoodDino
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | FastFoodDino
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKEASTEREGG0 = dword(0xdedf40)
    """
    [32-bit Pointer] Hashmap | Lock.EasterEgg.0
    +0x4
    ++0x1c
    +++0x20 = [32-bit] Easter Egg | 88 MPH
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKEASTEREGG1 = dword(0xdedf44)
    """
    [32-bit Pointer] Hashmap | Lock.EasterEgg.1
    +0x4
    ++0x1c
    +++0x20 = [32-bit] Easter Egg | Hidden Room
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKEASTEREGG2 = dword(0xdedf48)
    """
    [32-bit Pointer] Hashmap | Lock.EasterEgg.2
    +0x4
    ++0x1c
    +++0x20 = [32-bit] Easter Egg | Shoot the Crapper
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKEASTEREGG3 = dword(0xdedf4c)
    """
    [32-bit Pointer] Hashmap | Lock.EasterEgg.3
    +0x4
    ++0x1c
    +++0x20 = [32-bit] Easter Egg | Hidden Crate
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKEASTEREGG4 = dword(0xdedf54)
    """
    [32-bit Pointer] Hashmap | Lock.EasterEgg.4
    +0x4
    ++0x1c
    +++0x20 = [32-bit] Easter Egg | Feed the T. Rex
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKWEAPONBUBBLETROUBLE = dword(0xdee158)
    """
    [32-bit Pointer] Hashmap | Lock.Weapon.BubbleTrouble
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Weapons | BubbleTrouble
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CCHALLENGENAVIGATION = dword(0xdee1f8)
    """
    [32-bit Pointer] Hashmap | C.Challenge.Navigation
    +0x4
    ++0x1c = [32-bit] Completion Counter | Navigation Challenge
    """

    HASHMAP_CTUTORIAL1 = dword(0xdee248)
    """
    [32-bit Pointer] Hashmap | C.Tutorial.1
    +0x4
    ++0x1c = [32-bit] Completion Counter | Worminkle University
    """

    HASHMAP_CTUTORIAL2 = dword(0xdee258)
    """
    [32-bit Pointer] Hashmap | C.Tutorial.2
    +0x4
    ++0x1c = [32-bit] Completion Counter | Unsporting Behaviour
    """

    HASHMAP_CTUTORIAL3 = dword(0xdee25c)
    """
    [32-bit Pointer] Hashmap | C.Tutorial.3
    +0x4
    ++0x1c = [32-bit] Completion Counter | Mike's Secret Laboratory
    """

    HASHMAP_LOCKTASHSAFETYPIN = dword(0xdee2c4)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.SafetyPin
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | SafetyPin
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATCOWBOYR = dword(0xdee388)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Cowboy.R
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Cowboy.R (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYVALLEYOFDINOWORMS = dword(0xdee390)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.ValleyOfDinoWorms
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.ValleyOfDinoWorms
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATCOWBOYW = dword(0xdee3a0)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Cowboy.W
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Cowboy.W (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYROBINTHEHOOD = dword(0xdee450)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.RobInTheHood
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.RobInTheHood
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHCURLY = dword(0xdee4a8)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Curly
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Curly (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTDEATHMATCH10 = dword(0xdee544)
    """
    [32-bit Pointer] Hashmap | Lock.T.Deathmatch.10
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Deathmatch.10
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYLANDWORMSFORGOT = dword(0xdee5d0)
    """
    [32-bit Pointer] Hashmap | Lock.Story.LandWormsForgot
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | LandWormsForgot
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYROBINTHEHOOD = dword(0xdee5d4)
    """
    [32-bit Pointer] Hashmap | Lock.Story.RobInTheHood
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | RobInTheHood
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_DATATEAMBARRACKS = dword(0xdee64c)
    """
    [32-bit Pointer] Hashmap | DATA.TeamBarracks
    +0x4
    ++0x1c = [32-bit Pointer] TeamDataColective
    +++0x14 = [32-bit Pointer] XomContainerArray | High Scores
    ++++0x18 = [32-bit] Array Size (Always 20)
    ++++0x40 = [32-bit Pointer] Best Score [0] | Sniper Rifle Challenge
    +++++0x14 = [32-bit] Best Time in Seconds
    +++++0x18 = [32-bit Pointer] Player Name
    ++++0x44 = [32-bit Pointer] Best Score [1] | Jet Pack Challenge
    ++++0x48 = [32-bit Pointer] Best Score [2] | Super Sheep Challenge
    ++++0x4c = [32-bit Pointer] Best Score [3] | Icarus Potion Challenge
    ++++0x50 = [32-bit Pointer] Best Score [4] | Shotgun Challenge
    ++++0x54 = [32-bit Pointer] Best Score [5] | Accuracy Challenge
    ++++0x58 = [32-bit Pointer] Best Score [6] | Navigation Challenge
    ++++0x5c = [32-bit Pointer] Best Score [7] | Crate Collect Challenge
    ++++0x60 = [32-bit Pointer] Best Score [8] | Deathmatch 1
    ++++0x64 = [32-bit Pointer] Best Score [9] | Deathmatch 2
    ++++0x68 = [32-bit Pointer] Best Score [10] | Deathmatch 3
    ++++0x6c = [32-bit Pointer] Best Score [11] | Deathmatch 4
    ++++0x70 = [32-bit Pointer] Best Score [12] | Deathmatch 5
    ++++0x74 = [32-bit Pointer] Best Score [13] | Deathmatch 6
    ++++0x78 = [32-bit Pointer] Best Score [14] | Deathmatch 7
    ++++0x7c = [32-bit Pointer] Best Score [15] | Deathmatch 8
    ++++0x80 = [32-bit Pointer] Best Score [16] | Deathmatch 9
    ++++0x84 = [32-bit Pointer] Best Score [17] | Deathmatch 10
    ++++0x88 = [32-bit Pointer] Best Score [18] | Unused 1?
    ++++0x8c = [32-bit Pointer] Best Score [19] | Unused 2?
    +++0x18 = [32-bit Pointer] XomContainerArray | Teams Array
    ... Teams array is populated as teams are created, that means we need to check the array size before accessing certain teams otherwise the pointer will point to garbage data.
    ++++0x18 = [32-bit] Array Size
    .... 0x14 = Max Size
    ++++0x40 = [20x4 bytes] Array of Pointers to Teams
    ++++|0x0 = [32-bit] Team Data
    ++++|+0x1c = [32-bit Pointer] Costume | Face ID
    ++++|++0x0 = [ASCII] Face ID String
    ++++|+0x20 = [32-bit Pointer] Costume | Eyes ID
    ++++|++0x0 = [ASCII] Eyes ID String
    ++++|+0x24 = [32-bit Pointer] Costume | Hands ID
    ++++|++0x0 = [ASCII] Hands ID String
    ++++|+0x28 = [32-bit Pointer] Costume | Head ID
    ++++|++0x0 = [ASCII] Head ID String
    ++++|+0x2c = [32-bit Pointer] Custom Weapon ID
    ++++|++0x0 = [ASCII] Custom Weapon ID String
    ++++|+0x3c = [32-bit Pointer] Voice ID
    ++++|++0x0 = [ASCII] Voice ID String
    ++++|+0x40 = [32-bit Pointer] Flag ID
    ++++|++0x0 = [ASCII] Flag ID String
    ++++|+0x48 = [32-bit] Grave ID
    ++++|+0x4c = [32-bit] CPU Level
    ...... 0x5 = Max Level
    ++++|+0x50 = [32-bit] [Boolean] Is CPU Controlled
    ...... 0x0 = Human
    ...... 0x1 = CPU
    ++++|+0x58 = [32-bit Pointer] Worm Names
    ++++|++0x40 = [6x4 bytes] Array of Pointers to Worm Names
    ++++|++|0x0 = [32-bit Pointer] Worm Name
    ++++|++|+0x0 = [ASCII] Worm Name String
    ++++|+0x5c = [32-bit Pointer] Team Name
    ++++|++0x0 = [ASCII] Team Name String
    """

    HASHMAP_LOCKSTORYNOROOMFORERROR = dword(0xdee688)
    """
    [32-bit Pointer] Hashmap | Lock.Story.NoRoomForError
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | NoRoomForError
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSETDINOWORM = dword(0xdee6f4)
    """
    [32-bit Pointer] Hashmap | Lock.Set.Dinoworm
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Character Sets | Dinoworm
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTASHCHINESE = dword(0xdee714)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Chinese
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Chinese (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATSKULL = dword(0xdee730)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Skull
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Skull
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYDINERMIGHT = dword(0xdee790)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.DinerMight
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.DinerMight
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTCHALLENGEACCURACY = dword(0xdee7a8)
    """
    [32-bit Pointer] Hashmap | Lock.T.Challenge.Accuracy
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Challenge.Accuracy
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACEPIRATER = dword(0xdee848)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Pirate.R
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Pirate.R (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYNOROOMFORERROR = dword(0xdee84c)
    """
    [32-bit Pointer] Hashmap | C.Story.NoRoomForError
    +0x4
    ++0x1c = [32-bit] Completion Counter | No Room For Error
    """

    HASHMAP_LOCKFACEPIRATEW = dword(0xdee85c)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Pirate.W
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Pirate.W (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSOUNDSECRETAGENT = dword(0xdee8d0)
    """
    [32-bit Pointer] Hashmap | Lock.Sound.SecretAgent
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Sound Banks | SecretAgent (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACEPIRATEBE = dword(0xdee918)
    """
    [32-bit Pointer] Hashmap | Lock.Face.Pirate.Be
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | Pirate.Be (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_ELAPSEDROUNDTIME = dword(0xdee920)
    """
    [32-bit Pointer] Hashmap | ElapsedRoundTime
    +0x4
    ++0x1c = [32-bit] Elapsed Round Time in milliseconds
    """

    HASHMAP_LOCKTASHSMALLBLN = dword(0xdee978)
    """
    [32-bit Pointer] Hashmap | Lock.Tash.Small.Bln
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Mustache | Small.Bln (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYFASTFOODDINO = dword(0xdee9bc)
    """
    [32-bit Pointer] Hashmap | Lock.Story.FastFoodDino
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | FastFoodDino
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSCOWBOYR = dword(0xdee9c8)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Cowboy.R
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Cowboy.R (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSCOWBOYW = dword(0xdee9dc)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Cowboy.W
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Cowboy.W (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSETALIEN = dword(0xdee9f8)
    """
    [32-bit Pointer] Hashmap | Lock.Set.Alien
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Character Sets | Alien
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYFASTFOODDINO = dword(0xdeeb3c)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.FastFoodDino
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.FastFoodDino
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYNICETOSIEGE = dword(0xdeebd4)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.NiceToSiege
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.NiceToSiege
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSCHEMEBEGINNER = dword(0xdeec48)
    """
    [32-bit Pointer] Hashmap | Lock.Scheme.Beginner
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Game Styles | Beginner (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYNICETOSIEGE = dword(0xdeec98)
    """
    [32-bit Pointer] Hashmap | Lock.Story.NiceToSiege
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | NiceToSiege
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATHOCKEY = dword(0xdeece4)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Hockey
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Hockey
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKFACENVISION = dword(0xdeed00)
    """
    [32-bit Pointer] Hashmap | Lock.Face.NVision
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Spectacles | NVision
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYSTORMTHECASTLE = dword(0xdeed14)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.StormTheCastle
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.StormTheCastle
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSTORYHIGHNOON = dword(0xdeedf8)
    """
    [32-bit Pointer] Hashmap | Lock.Story.HighNoon
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Story | HighNoon
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPUNIVERSITYCHALLENGED = dword(0xdeee90)
    """
    [32-bit Pointer] Hashmap | Lock.Map.UniversityChallenged
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | UniversityChallenged
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_CSTORYGIBBONTAKE = dword(0xdeee94)
    """
    [32-bit Pointer] Hashmap | C.Story.GibbonTake
    +0x4
    ++0x1c = [32-bit] Completion Counter | Gibbon Take
    """

    HASHMAP_LOCKHATBASEBALLT17 = dword(0xdeeedc)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Baseball.T17
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Baseball.T17
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKSETCYBERWORM = dword(0xdeeef4)
    """
    [32-bit Pointer] Hashmap | Lock.Set.Cyberworm
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Character Sets | Cyberworm
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKAWARD10 = dword(0xdeef00)
    """
    [32-bit Pointer] Hashmap | Lock.Award.10
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Trophy | Bronze Damage
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKAWARD11 = dword(0xdeef04)
    """
    [32-bit Pointer] Hashmap | Lock.Award.11
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Trophy | Body Count
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKAWARD12 = dword(0xdeef08)
    """
    [32-bit Pointer] Hashmap | Lock.Award.12
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Trophy | Barrel Buster
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKAWARD13 = dword(0xdeef0c)
    """
    [32-bit Pointer] Hashmap | Lock.Award.13
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Trophy | Rocketeer
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKAWARD14 = dword(0xdeef10)
    """
    [32-bit Pointer] Hashmap | Lock.Award.14
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Trophy | Greedy Worm
    ... 0x0 = Locked
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYCHUTETOVICTORY = dword(0xdeefa4)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.ChuteToVictory
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.ChuteToVictory
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATHELMET = dword(0xdeefd0)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.Helmet
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | Helmet (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATFLATCAP = dword(0xdef080)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.FlatCap
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | FlatCap (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHATSOVIETARMY = dword(0xdef0a4)
    """
    [32-bit Pointer] Hashmap | Lock.Hat.SovietArmy
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hats | SovietArmy (Pre-Unlocked)
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKTSTORYCARPETCAPERS = dword(0xdef10c)
    """
    [32-bit Pointer] Hashmap | Lock.T.Story.CarpetCapers
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Time Bonus | Story.CarpetCapers
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSPUNK = dword(0xdef12c)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Punk
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Punk
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSPUNKG = dword(0xdef15c)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Punk.G
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Punk.G
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKHANDSPUNKR = dword(0xdef188)
    """
    [32-bit Pointer] Hashmap | Lock.Hands.Punk.R
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Worm Hands | Punk.R
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    HASHMAP_LOCKMAPVALLEYOFDINOWORMS = dword(0xdef190)
    """
    [32-bit Pointer] Hashmap | Lock.Map.ValleyOfDinoWorms
    +0x4
    ++0x1c = [32-bit Pointer] LockedContainer
    +++0x20 = [32-bit] Map | ValleyOfDinoWorms
    ... 0x0 = Locked
    ... 0x1 = Available
    ... 0x2 = Unlocked
    """

    BASE_LUA_POINTER = dword(0xdf7884)
    """
    [32-bit Pointer] Base Lua Pointer
    0x0 = Lua script unloaded
    Note: unloads on the same frame a mission is completed while still being ingame

    Read https://github.com/wormi-ra/RA-Scripts/blob/main/docs/Lua.md for more details
    Lua version 5.0.1

    +0x38 = [32-bit Pointer] Lua State
    ++0x10 = [32-bit Pointer] Global State
    +++0x0 = [32-bit Pointer] String Hash Table
    +++0x8 = [32-bit] String Table Size
    ++0x44 = [32-bit Pointer] Global Table
    +++0x7 = [8-bit] LSize
    ... 0x0 = 1
    ... 0x1 = 2
    ... 0x2 = 4
    ... 0x3 = 8
    ... 0x4 = 16
    ... 0x5 = 32
    ... 0x6 = 64
    ... 0x7 = 128
    ... 0x8 = 256
    ... 0x9 = 512
    ... 0xa = 1024
    ... 0xb = 2048
    ... 0xc = 4096
    ... 0xd = 8192 (Theoretical max)
    +++0x10 = [32-bit Pointer] Global Node Vector
    ... Dynamic Array of NSize x 20 bytes Node Structure
    ... NSize = (1 << LSize)
    ... The offset of a given node is calculated using the following formula:
    ... (StringHash % NSize) * 20
    ... StringHash being the precomputed Lua string hash of said variable and
    ... LSize being the Log2 size of the vector
    ...
    ++++0x0 = [20 bytes] Node Structure
    ++++|0x0 = [32-bit] Key Type
    ..... Always 0x4 (String)
    ++++|0x4 = [32-bit Pointer] Key
    ++++|+0x8 = [32-bit] String Hash
    ++++|+0xc = [32-bit] String Length
    ++++|+0x10 = [ASCII] Key String
    ++++|0x8 = [32-bit] Value Type
    ..... 0x0 = Null (Always 0x0)
    ..... 0x1 = Boolean (0x0 or 0x1)
    ..... 0x2 = LightUserData (Pointer)
    ..... 0x3 = Number (Float)
    ..... 0x4 = String (Pointer)
    ..... 0x5 = Table (Pointer)
    ..... 0x6 = Function (Pointer)
    ..... 0x7 = UserData (Pointer)
    ..... 0x8 = Thread (Pointer)
    ++++|0xc = [32-bit] Value or Pointer
    ++++|0x10 = [32-bit Pointer] Next Node
    """

