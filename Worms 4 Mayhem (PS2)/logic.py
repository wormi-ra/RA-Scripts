from typing import Literal
from pycheevos.core.helpers import *
from pycheevos.core.constants import *
from pycheevos.core.condition import Condition
from pycheevos.core.value import MemoryExpression
from pycheevos.models.leaderboard import Leaderboard
from pycheevos.models.set import Achievement
from memory import Memory
import csv

class XData:
    DATA: dict

    @staticmethod
    def init():
        with open('data/xdata.csv', newline='') as csvfile:
            XData.DATA = {
                row["key"]: int(row["address"], 16)
                for row in csv.DictReader(csvfile)
            }

    @staticmethod
    def base(key: str):
        # return dword(XData.DATA[key])
        return Memory.XDATARESOURCEMANAGER >> dword(0x18) >> dword(XData.DATA[key] - 0xde74c0)

    @staticmethod
    def get_value(key: str, type_override = dword) -> MemoryExpression:
        return XData.base(key) >> dword(0x4) >> type_override(0x1c)

    @staticmethod
    def on_value_changed(key: str, type_override = dword) -> MemoryExpression:
        return XData.base(key) >> dword(0x4) >> delta(type_override(0x1c)) != type_override(0x1c)

    @staticmethod
    def on_value_decreased(key: str, type_override = dword)  -> MemoryExpression:
        return XData.base(key) >> dword(0x4) >> delta(type_override(0x1c)) > type_override(0x1c)

    @staticmethod
    def on_value_increased(key: str, type_override = dword)  -> MemoryExpression:
        return XData.base(key) >> dword(0x4) >> delta(type_override(0x1c)) < type_override(0x1c)


class Controller:
    class Button(Enum):
        L2 = 0
        R2 = 1
        L1 = 2
        R1 = 3
        TRIANGLE = 4
        O = 5
        X = 6
        SQUARE = 7
        SELECT = 8
        L3 = 9
        R3 = 10
        START = 11
        UP = 12
        RIGHT = 13
        DOWN = 14
        LEFT = 15

    @staticmethod
    def button_pressed(button: Button):
        addr = [
            Memory.CONTROLLER_BUTTON_PRESSED_PRIMARY,
            Memory.CONTROLLER_BUTTON_PRESSED_SECONDARY,
        ][button.value // 8].address
        return [
            bit0, bit1, bit2, bit3, bit4, bit5, bit6, bit7
        ][button.value % 8](addr)

    @staticmethod
    def plugged():
        return Memory.CONTROLLER_STATE == value(0x6)


class Unlock:
    class Type:
        STORY = -7
        TUTORIAL = -6
        TIME_BONUS = -5
        TROPHY = -4
        EASTER_EGG = -3
        CHALLENGE = -2
        DEATHMATCH = -1
        NONE = 0x0
        SOUND = 0x1
        MAP = 0x2
        HAT = 0x3
        FACE = 0x4
        HAND = 0x5
        MUSTACHE = 0x6
        WEAPON = 0x7
        SCHEME = 0x8
        SET = 0x9

    UNLOCKS: list['Unlock'] = []

    key: str
    type: int

    def __init__(self, key: str, type: int = 0):
        self.key = key
        self.type = type

    @staticmethod
    def init():
        with open("data/unlocks.csv") as file:
            for row in csv.DictReader(file):
                key = str(row["Key"])
                utype = str(row["Type"])
                # addr = int(row["Address"], 16)
                preunlock = int(row["PreUnlocked"]) == 1
                if preunlock:
                    continue
                Unlock.UNLOCKS.append(Unlock(
                    key=key,
                    type=Unlock.Type.__dict__[utype],
                ))

    def locked(self):
        return XData.get_value(self.key) >> dword(0x20)

    def on_unlock(self):
        return group(
            (XData.get_value(self.key) >> delta(dword(0x20))) < value(0x2),
            (XData.get_value(self.key) >> dword(0x20)) == value(0x2)
        )

    @staticmethod
    def get_unlock(key: str):
        return next(filter(lambda e: e.key == key, Unlock.UNLOCKS))

    @staticmethod
    def on_unlock_type(type: int):
        unlocks = list(filter(lambda e: e.type == type, Unlock.UNLOCKS))
        return group(
            [
                add_source(delta(unlock.locked()) / 2)
                for unlock in unlocks
            ],
            value(0) < value(len(unlocks)),
            [
                add_source(unlock.locked() / 2)
                for unlock in unlocks
            ],
            value(0) == value(len(unlocks))
        )


class Weapons:
    NONE = 0x0
    BAZOOKA = 0x1
    GRENADE = 0x2
    CLUSTER_BOMB = 0x3
    AIR_STRIKE = 0x4
    DYNAMITE = 0x5
    HOLY_HAND_GRENADE = 0x6
    BANANA_BOMB = 0x7
    LAND_MINE = 0x8
    SHOTGUN = 0x9
    BASEBALL_BAT = 0xa
    PROD = 0xb
    FIRE_PUNCH = 0xc
    HOMING_MISSILE = 0xd
    FLOOD = 0xe
    SHEEP = 0xf
    GAS_CANISTER = 0x10
    OLD_WOMAN = 0x11
    CONCRETE_DONKEY = 0x12
    SUPER_SHEEP = 0x13
    STARBURST = 0x14
    CUSTOM_WEAPON = 0x15
    ALIEN_ABDUCTION = 0x16
    FATKINS_STRIKE = 0x17
    INFLATABLE_SCOUSER = 0x18
    TAIL_NAIL = 0x19
    POISON_ARROW = 0x1a
    SENTRY_GUN = 0x1b
    SNIPER = 0x1c
    BOVINE_BLITZ = 0x1d
    GIRDER = 0x22
    NINJA_ROPE = 0x23
    PARACHUTE = 0x24
    JETPACK = 0x25
    SKIP_GO = 0x26
    SURRENDER = 0x27
    WORM_SELECT = 0x28
    BUBBLE_TROUBLE = 0x29
    ICARUS_POTION = 0x2a


class Inventory:
    class InventoryType(Enum):
        WORM = 0
        TEAM = 1
        ALLIANCE = 2

    @staticmethod
    def get_inventory(index: int, itype: InventoryType = InventoryType.TEAM):
        address = [
            Memory.WORM_INVENTORY_INSTANCES_ARRAY,
            Memory.TEAM_INSTANCES_INVENTORY_ARRAY,
            Memory.ALLIANCE_INSTANCES_INVENTORY_ARRAY,
        ][itype.value] + (4 * index)
        return dword(address) >> dword(0x4) >> dword(0x1c)

    @staticmethod
    def get_ammo_address(weapon: int):
        return byte({
            Weapons.BAZOOKA: 0x15,
            Weapons.GRENADE: 0x12,
            Weapons.CLUSTER_BOMB: 0x11,
            Weapons.AIR_STRIKE: 0x10,
            Weapons.DYNAMITE: 0xf,
            Weapons.HOLY_HAND_GRENADE: 0xe,
            Weapons.BANANA_BOMB: 0xd,
            Weapons.LAND_MINE: 0xc,
            Weapons.SHOTGUN: 0xb,
            Weapons.BASEBALL_BAT: 0xa,
            Weapons.PROD: 0x9,
            Weapons.FIRE_PUNCH: 0x8,
            Weapons.HOMING_MISSILE: 0x7,
            Weapons.FLOOD: 0x6,
            Weapons.SHEEP: 0x5,
            Weapons.GAS_CANISTER: 0x4,
            Weapons.OLD_WOMAN: 0x3,
            Weapons.CONCRETE_DONKEY: 0x2,
            Weapons.SUPER_SHEEP: 0x1,
            Weapons.STARBURST: 0x1f,
            Weapons.CUSTOM_WEAPON: 0x20,
            Weapons.ALIEN_ABDUCTION: 0x1e,
            Weapons.FATKINS_STRIKE: 0x1d,
            Weapons.INFLATABLE_SCOUSER: 0x1c,
            Weapons.TAIL_NAIL: 0x1b,
            Weapons.POISON_ARROW: 0x19,
            Weapons.SENTRY_GUN: 0x18,
            Weapons.SNIPER: 0x17,
            Weapons.BOVINE_BLITZ: 0x16,
            Weapons.GIRDER: 0x0,
            Weapons.NINJA_ROPE: 0x28,
            Weapons.PARACHUTE: 0x27,
            Weapons.JETPACK: 0x25,
            Weapons.SKIP_GO: 0x24,
            Weapons.SURRENDER: 0x23,
            Weapons.WORM_SELECT: 0x22,
            Weapons.BUBBLE_TROUBLE: 0x13,
            Weapons.ICARUS_POTION: 0x21,
        }[weapon] + 0x14)

    @staticmethod
    def get_ammo(weapon: int, index: int, itype: InventoryType = InventoryType.TEAM):
        return Inventory.get_inventory(index, itype) >> Inventory.get_ammo_address(weapon)

    @staticmethod
    def on_ammo_increase(weapon: int, index: int, itype: InventoryType = InventoryType.TEAM):
        return Inventory.get_inventory(index, itype) >> delta(Inventory.get_ammo_address(weapon)) < (Inventory.get_ammo_address(weapon))

    @staticmethod
    def on_ammo_decrease(weapon: int, index: int, itype: InventoryType = InventoryType.TEAM):
        return Inventory.get_inventory(index, itype) >> delta(Inventory.get_ammo_address(weapon)) > (Inventory.get_ammo_address(weapon))


class Mission:
    class Type:
        TUTORIAL = 0
        STORY = 1
        CHALLENGE = 2
        MULTIPLAYER = 3

    ALL: list['Mission'] = []
    TUTORIAL: list['Mission'] = []
    STORY: list['Mission'] = []
    CHALLENGE: list['Mission'] = []
    MULTIPLAYER: list['Mission'] = []

    index: int
    mtype: int
    name: str
    script: str
    time_bonus: int
    teams: list

    def __init__(self, index: int, mtype: int, name: str, script: str, key: str, time_bonus: int, teams: list) -> None:
        self.index = index
        self.mtype = mtype
        self.name = name
        self.script = script
        self.key = key
        self.time_bonus = time_bonus
        self.teams = teams

    @staticmethod
    def init():
        with open('data/levels.csv', newline='') as csvfile:
            for row in csv.DictReader(csvfile):
                mtypes = {
                    "Tutorial": Mission.Type.TUTORIAL,
                    "Story": Mission.Type.STORY,
                    "Challenge": Mission.Type.CHALLENGE,
                    "Deathmatch": Mission.Type.CHALLENGE,
                    "Multiplayer": Mission.Type.MULTIPLAYER,
                }
                mission = Mission(
                    index=int(row["Index"]),
                    mtype=mtypes[row["Type"]],
                    name=row["Name"],
                    script=row["Script"],
                    key=row["Key"],
                    time_bonus=int(row["Time Bonus"] or 0),
                    teams=[]
                )
                Mission.ALL.append(mission)
                {
                    Mission.Type.STORY: Mission.STORY,
                    Mission.Type.TUTORIAL: Mission.TUTORIAL,
                    Mission.Type.CHALLENGE: Mission.CHALLENGE,
                    Mission.Type.MULTIPLAYER: Mission.MULTIPLAYER,
                }[mission.mtype].append(mission)

    def is_deathmatch(self):
        return self.script.startswith("Deathmatch")

    @staticmethod
    def current_script():
        return XData.get_value("GameLogic.CurrentScript")

    def is_selected(self):
        return group(
            remember(Mission.current_script()),
            string_equals(0x0, f"{self.script}\0", transform=lambda addr: recall() >> addr)
        )

    def is_loaded(self):
        return (
            self.is_selected() &
            Worms4Mayhem.is_ingame()
        )

    def on_start(self):
        return (
            self.is_loaded() &
            (delta(XData.get_value("ElapsedRoundTime")) == 0) &
            (XData.get_value("ElapsedRoundTime") != 0)
        )

    def on_loaded(self):
        return (
            self.is_selected() &
            (delta(Worms4Mayhem.ingame_ptr()) == 0x0) &
            (Worms4Mayhem.ingame_ptr() != 0x0)
        )
    
    @staticmethod
    def on_leave():
        return (
            (delta(Worms4Mayhem.ingame_ptr()) != 0x0) &
            (Worms4Mayhem.ingame_ptr() == 0x0)
        )

    def time_bonus_on_pace(self):
        return (
            (XData.get_value("ElapsedRoundTime") < value(self.time_bonus * 1000))
        )

    def on_complete(self):
        return (
            XData.on_value_increased(f"C.{self.key}")
        )

    def completion_unlock(self):
        return (
            (XData.get_value(f"Lock.{self.key}")) >> dword(0x20)
        )

    def time_bonus_unlock(self):
        return (
            (XData.get_value(f"Lock.T.{self.key}")) >> dword(0x20)
        )

    def on_completion_unlock(self):
        return (
            (delta(self.completion_unlock()) == 0) &
            (self.completion_unlock() == 2)
        )

    def on_time_bonus_unlock(self):
        return (
            (delta(self.time_bonus_unlock()) == 0) &
            (self.time_bonus_unlock() == 2)
        )

    def generate_leaderboard(self, lb: Leaderboard):
        lb.title = f"Time Trial - {self.name}"
        lb.description = f"Complete \"{self.name}\" as fast as possible"
        lb.lower_is_better = True
        lb.format = LeaderboardFormat.MILLISECS # Centisecs
        lb.set_start(group(
            self.is_loaded(),
            self.on_complete(),
        ))
        lb.set_cancel(always_false())
        lb.set_submit(always_true())
        lb.set_value(group(
            measured(XData.get_value("ElapsedRoundTime") / 10),
        ))

    def get_challenge_data(self):
        if self.mtype != Mission.Type.CHALLENGE:
            raise ValueError(f"Mission is not a challenge: {self.name}")
        return (
            XData.get_value("DATA.TeamBarracks")
            >> MemoryExpression(dword(0x14))._build_conditions("+", value(self.index * 4))
            >> dword(0x40)
        )

    def get_challenge_time(self):
        return (self.get_challenge_data() >> dword(0x14))

    @staticmethod
    def check_high_score_array_size():
        return (
            XData.get_value("DATA.TeamBarracks")
            >> dword(0x14) >> dword(0x18)
        ) == 20

    @staticmethod
    def generate_challenge_trophies(ach: Achievement, challenges: list["Mission"]):
        pass
        # is_deathmatch = challenges[0].is_deathmatch()
        # game_awarded = XData.get_value("MCa.GameAwarded")
        # ach.add_alt(group(
        #     pause_if(~Worms3D.check_serial()),
        #     # make sure the high score array is initialized before accumulating hits
        #     pause_if(~Worms3D.game_booted()),
        #     pause_if(~Mission.check_high_score_array_size()),
        #     *(
        #         add_hits(chall.has_challenge_time()).with_hits(1)
        #         for chall in challenges
        #     ),
        #     measured(always_false()).with_hits(len(challenges)),
        #     group(*(
        #         or_next(chall.was_loaded())
        #         for chall in challenges
        #     )).with_flag(Flag.NONE),
        #     group(
        #         remember(XData.get_value("MCa.LastGameTime")),
        #         (
        #             XData.get_value("MCa.BestGold") > recall() if is_deathmatch
        #             else XData.get_value("MCa.BestGold") < recall()
        #         )
        #     ),
        #     delta(game_awarded) == 0,
        #     game_awarded == 1,
        #     reset_if(XData.on_value_changed("PS2.CurrSlot")),
        # ))


class Worm:
    id: int
    team: int

    class Instance(MemoryExpression):
        def __init__(self, expression: MemoryExpression):
            super().__init__(expression.terms[0][0], Flag.NONE)
            self.terms = expression.terms[:]

        @property
        def team(self):
            return self >> byte(0x12b)

        @property
        def health(self):
            return self >> word(0x11e)

        @property
        def equipped_weapon(self):
            return self >> dword(0xd8)

        @property
        def animation_state(self):
            return self >> dword(0x108)

        @property
        def is_active(self):
            return self >> byte(0x12f)

        @property
        def using_icarus(self):
            return self >> bit6(0x10c)

        @property
        def is_alien(self):
            return self >> bit2(0x10d)

        def on_death(self):
            return (
                (delta(self.health) != 0) &
                (self.health == 0)
            )

        def on_revive(self):
            return (
                (delta(self.health) == 0) &
                (self.health != 0)
            )

        def on_healed(self):
            return (
                self.health > delta(word(0x11e))
            )

        def on_jump(self):
            return (
                (delta(self.animation_state) == 0x1) & # About to jump
                (self.animation_state == 0x2) # Jumping
            )
        
        def is_alive(self):
            return self.health > 0

        def using_parachute(self):
            return self >> bit1(0x110)


    def __init__(self, id: int = -1, team: int = -1) -> None:
        self.id = id
        self.team = team

    @staticmethod
    def get_worm_array():
        return dword(Memory.WORM_DATA_INSTANCES_ARRAY)

    def get_instance(self):
        if self.id == -1:
            raise ValueError("Cannot get instance of worm ID -1")
        return Worm.Instance(
            dword(Worm.get_worm_array().address + self.id * 4)
            >> dword(0x4) >> dword(0x1c)
        )

    @staticmethod
    def get_active_worm():
        return Worm.Instance(
            (XData.get_value("ActiveWormIndex") * value(4))
            >> Worm.get_worm_array() >> dword(0x4) >> dword(0x1c)
        )

    @staticmethod
    def on_attack():
        return (XData.on_value_changed("Weapon.GraphicalLaunchLocation"))


class Team:
    id: int

    class Instance(MemoryExpression):
        def __init__(self, expression: MemoryExpression):
            super().__init__(expression.terms[0][0], Flag.NONE)
            self.terms = expression.terms[:]

        @property
        def is_local(self):
            return self >> byte(0x3c)

        @property
        def is_ai_controlled(self):
            return self >> byte(0x43)

        @property
        def skill(self):
            return self >> byte(0x3d)

        @property
        def allied_group(self):
            return self >> byte(0x45)

    def __init__(self, id: int = -1) -> None:
        self.id = id

    @staticmethod
    def get_team_array():
        return dword(Memory.TEAM_DATA_INSTANCES_ARRAY)

    def get_instance(self):
        if self.id == -1:
            raise ValueError("Cannot get instance of team ID -1")
        return Team.Instance(
            dword(Team.get_team_array().address + self.id * 4)
            >> dword(0x4) >> dword(0x1c)
        )

    @staticmethod
    def get_active_team():
        return Team.Instance(
            (XData.get_value("CurrentTeamIndex") * value(4))
            >> Team.get_team_array() >> dword(0x4) >> dword(0x1c)
        )

    def get_starting_worm_count(self):
        offset = [
            0x54, 0xb8, 0x108, 0x178
        ][self.id]
        return (
            XData.get_value("GM.GameInitData") 
            >> dword(offset)
        )

    def get_handicap(self):
        offset = [
            0x18, 0xac, 0x118, 0x148
        ][self.id]
        return (
            XData.get_value("GM.GameInitData") 
            >> dword(offset)
        )

    def get_color(self):
        offset = [
            0x20, 0x84, 0x174, 0x150
        ][self.id]
        return (
            XData.get_value("GM.GameInitData") 
            >> dword(offset)
        )


class TeamPersist:
    id: int

    class Instance(MemoryExpression):
        def __init__(self, expression: MemoryExpression):
            super().__init__(expression.terms[0][0], Flag.NONE)
            self.terms = expression.terms[:]

        @property
        def rounds_won(self):
            return self >> dword(0x14)

        def on_round_win(self):
            return self >> delta(dword(0x14)) < dword(0x14)

    def __init__(self, id: int = -1) -> None:
        self.id = id

    @staticmethod
    def get_team_array():
        return  dword(Memory.TEAM_PERSIST_INSTANCES_ARRAY)

    def get_instance(self):
        if self.id == -1:
            raise ValueError("Cannot get instance of team ID -1")
        return TeamPersist.Instance(
            dword(TeamPersist.get_team_array().address + self.id * 4)
            >> dword(0x4) >> dword(0x1c)
        )

    @staticmethod
    def get_active_team():
        return Team.Instance(
            (XData.get_value("CurrentTeamIndex") * value(4))
            >> Team.get_team_array() >> dword(0x4) >> dword(0x1c)
        )


class Wormpot:
    class Effect:
        EMPTY_REEL = 0x1
        SUPER_EXPLOSIVES = 0x2
        SUPER_CLUSTERS = 0x3
        SUPER_ANIMALS = 0x4
        SUPER_FIREARMS = 0x5
        SUPER_HAND_TO_HAND = 0x6
        WORMS_ONLY_DROWN = 0x7
        DAVID_AND_GOLIATH = 0x8
        MAX_FALL_DAMAGE = 0x9
        DOUBLE_DAMAGE = 0xa
        CRATES_EVERYWHERE = 0xb
        SPECIALISTS = 0xc
        NO_COWARDS = 0xd
        MAX_HEALTH_DROPS = 0xe
        WIND_AFFECTS_ALL = 0xf
        ENERGY_OR_ENEMY = 0x10
        CRATE_DROPS_ONLY = 0x11
        STICKY_MODE = 0x12
        SLIPPY_MODE = 0x13
        LOW_GRAVITY = 0x14
        NO_JUMPING = 0x15
        TUG_O_WORMS = 0x16
        WIND_AFFECTS_GUNS = 0x17
        QUICK_WALK = 0x18
        NO_BLIMP_VIEW = 0x19
        MINE_RESPAWN = 0x1a
        MULTIPLE_GIRDERS = 0x1b
        DIM_MAK = 0x1c
        NO_BOMBING = 0x1d
        VAMPIRE = 0x1e
        VITAL_WORM = 0x1f
        SUPER_SECRET_WEAPONS = 0x20
        DONOR_CARD = 0x21
        GIRDERS_ONLY = 0x22
        WIND_AFFECTS_WORMS = 0x23
        JUMPING_ONLY = 0x24
        ON_SHOT_ONE_KILL = 0x25

    @staticmethod
    def is_active(effect: int):
        return XData.get_value("WormPot") >> byte({
            Wormpot.Effect.SUPER_EXPLOSIVES: 0x3c,
            Wormpot.Effect.SUPER_CLUSTERS: 0x3b,
            Wormpot.Effect.SUPER_ANIMALS: 0x39,
            Wormpot.Effect.SUPER_FIREARMS: 0x3a,
            Wormpot.Effect.SUPER_HAND_TO_HAND: 0x38,
            Wormpot.Effect.WORMS_ONLY_DROWN: 0x54,
            Wormpot.Effect.DAVID_AND_GOLIATH: 0x37,
            Wormpot.Effect.MAX_FALL_DAMAGE: 0x36,
            Wormpot.Effect.DOUBLE_DAMAGE: 0x35,
            Wormpot.Effect.CRATES_EVERYWHERE: 0x34,
            Wormpot.Effect.SPECIALISTS: 0x33,
            Wormpot.Effect.NO_COWARDS: 0x32,
            Wormpot.Effect.MAX_HEALTH_DROPS: 0x31,
            Wormpot.Effect.WIND_AFFECTS_ALL: 0x50,
            Wormpot.Effect.ENERGY_OR_ENEMY: 0x2e,
            Wormpot.Effect.CRATE_DROPS_ONLY: 0x2d,
            Wormpot.Effect.STICKY_MODE: 0x43,
            Wormpot.Effect.SLIPPY_MODE: 0x2c,
            Wormpot.Effect.LOW_GRAVITY: 0x53,
            Wormpot.Effect.NO_JUMPING: 0x52,
            Wormpot.Effect.TUG_O_WORMS: 0x51,
            Wormpot.Effect.WIND_AFFECTS_GUNS: 0x30,
            Wormpot.Effect.QUICK_WALK: 0x4f,
            Wormpot.Effect.NO_BLIMP_VIEW: 0x4e,
            Wormpot.Effect.MINE_RESPAWN: 0x4d,
            Wormpot.Effect.MULTIPLE_GIRDERS: 0x3e,
            Wormpot.Effect.DIM_MAK: 0x47,
            Wormpot.Effect.NO_BOMBING: 0x46,
            Wormpot.Effect.VAMPIRE: 0x44,
            Wormpot.Effect.VITAL_WORM: 0x3d,
            Wormpot.Effect.SUPER_SECRET_WEAPONS: 0x42,
            Wormpot.Effect.DONOR_CARD: 0x41,
            Wormpot.Effect.GIRDERS_ONLY: 0x40,
            Wormpot.Effect.WIND_AFFECTS_WORMS: 0x3f,
            Wormpot.Effect.JUMPING_ONLY: 0x48,
            Wormpot.Effect.ON_SHOT_ONE_KILL: 0x2f,
        }[effect])


class StringMap:
    strings: list[str]

    def __init__(self, strings: list[str]) -> None:
        self.strings = strings

    def generate(self, addr: MemoryExpression | MemoryValue, offset: int = 0, endianness: Literal['little', 'big'] = "big", encoding: str = "ascii"):
        return "$".join([
            group(
                measured_if(self.equals(addr, self.strings[i], offset, endianness, encoding)),
                measured(value(i+1))
            ).render()
            for i in range(len(self.strings))
        ])
        

    def equals(self, addr: MemoryExpression | MemoryValue, cmp: int | str, offset: int = 0, endianness: Literal['little', 'big'] = "big", encoding: str = "ascii"):
        if isinstance(cmp, int):
            string = self.strings[cmp]
        else:
            string = cmp
        assert string in self.strings
        b = string.encode(encoding)
        length = len(b)
        conds: list[tuple] = []
        candidates = [s.encode(encoding) for s in self.strings]
        i = 0
        while len(candidates) > 1 and i < length:
            chunk = b[i: i + 4]
            size = {
                "little": {
                    1: byte,
                    2: word,
                    3: tbyte,
                    4: dword,
                },
                "big": {
                    1: byte,
                    2: word_be,
                    3: tbyte_be,
                    4: dword_be,
                }
            }[endianness][len(chunk)]
            candidates = [s for s in candidates if s[i: i + 4] == chunk]
            lvalue = size(offset + i)
            rvalue = value(int.from_bytes(chunk, byteorder=endianness))
            conds.append((lvalue, rvalue))
            i += 4
        if len(conds) == 1:
            base = addr
        else:
            base = recall()
        logic = group(*[and_next(base >> lvalue == rvalue) for lvalue, rvalue in conds]).with_flag(Flag.NONE)
        if len(conds) != 1:
            logic.insert(0, remember(addr))
        return logic


class Lua:
    NODESIZE = 20

    class Node:
        key: str
        hashstr: int
        address: MemoryExpression

        def __init__(self, key: str, address: MemoryExpression) -> None:
            self.key = key
            self.hashstr = Lua.string_hash(key)
            self.address = address

        def get_hash(self):
            return self.address >> dword(0x4) >> dword(0x8)

        def get_value(self, type = float32):
            return self.address >> type(0xc)

    @staticmethod
    def base_pointer():
        return Memory.GAME_STATE >> dword(0x14) >> dword(0x0) >> dword(0x564)
        # return Memory.BASE_LUA_POINTER

    @staticmethod
    def string_hash(s: str)-> int:
        l = len(s)
        h = l
        step = (l >> 5) + 1
        i = l
        while i >= step:
            h = (h ^ ((h << 5) + (h >> 2) + ord(s[i-1]))) & 0xffffffff
            i -= step
        return h

    @staticmethod
    def get_index(key: str, lsize: int):
        return Lua.string_hash(key) % (1 << lsize)

    @staticmethod
    def get_node(key: str, lsize: int, depth: int):
        offset = Lua.get_index(key, lsize) * Lua.NODESIZE
        address = Lua.base_pointer() >> dword(0x38) >> dword(0x44)
        address = address >> MemoryExpression(Condition(dword(0x10), "+", value(offset)), start_flag=Flag.ADD_ADDRESS)
        while depth > 0:
            address >>= dword(0x10)
            depth -= 1
        return Lua.Node(key, address)


class Worms4Mayhem:
    @staticmethod
    def init():
        XData.init()
        Unlock.init()
        Mission.init()

    # @staticmethod
    # def current_gamemode():
    #     return XData.get_value("MCa.CurrentMissionType")

    # @staticmethod
    # def current_mission():
    #     return XData.get_value("MCa.CurrentMission")

    @staticmethod
    def current_team():
        return XData.get_value("CurrentTeamIndex")

    @staticmethod
    def game_booted():
        return Memory.STATE_GAME_INITIALIZED == value(0x1)

    @staticmethod
    def current_menu():
        return XData.get_value("FE.CurrentMenu")

    @staticmethod
    def is_in_menu():
        return Worms4Mayhem.current_menu() >> byte(0x0) != value(0x0)

    @staticmethod
    def menu_selected(menu_id: str):
        return group(
            remember(Worms4Mayhem.current_menu()),
            string_equals(0x0, f"{menu_id}\0", transform=lambda addr: recall() >> addr)
        )

    @staticmethod
    def ingame_ptr():
        return Memory.INGAME_POINTER

    @staticmethod
    def is_ingame():
        return Worms4Mayhem.ingame_ptr() != value(0x0)

    @staticmethod
    def is_in_attract():
        return (
            Memory.UI_RELATED_BASE_POINTER >> dword(0x9c) >> dword(0x134)
        ) != value(0x0)
        # return Memory.ATTRACT_MODE != value(0x0)

    @staticmethod
    def is_paused():
        return Memory.GAME_STATE >> byte(0x38)

    @staticmethod
    def is_watching_cutscene():
        # TODO
        pass

    @staticmethod
    def is_loading():
        return Memory.STATE_LOADING

    @staticmethod
    def watching_fmv():
        return Memory.FMV_FRAME_COUNTER > 0

    @staticmethod
    def number_of_teams():
        return (
            XData.get_value("GM.GameInitData") 
            >> dword(0xd8)
        )

    @staticmethod
    def frame_counter():
        counter = Memory.GLOBAL_FRAME_COUNTER
        return group(
            remember(counter % value(5)),
            add_hits(recall() == 0),
            (delta(counter) != counter),
        )

    @staticmethod
    def generate_multiplayer_challenge(ach: Achievement, scheme_name: str, land_name: str, gamemode: str = "stdvs,wormpot", skill = 5, player_worms = 4, enemy_worms = 4, wormpot = []):
        mission = Mission(0, Mission.Type.MULTIPLAYER, name=gamemode, script=gamemode, key="", time_bonus=0, teams=[])
        scheme = XData.get_value("FE.LastSchemeUserSelected")
        land = XData.get_value("WXD.Level.Current")
        if land_name[-1] == "*":
            land_name = land_name[:-1]
        else:
            land_name = f"{land_name}\0"
        ach.add_core(group(
            mission.is_loaded(),
            Worms4Mayhem.number_of_teams() == 2,
            remember(scheme),
            string_equals(0x0, f"{scheme_name}\0", transform=lambda val: recall() >> val),
            remember(land),
            string_equals(0x0, land_name, transform=lambda val: recall() >> val),
            *(
                Wormpot.is_active(effect) == value(1)
                for effect in wormpot
            ),
        ))
        for team_id in range(2):
            team_persist = TeamPersist(team_id).get_instance()
            team = Team(team_id).get_instance()
            enemy_team = Team(team_id ^ 1).get_instance()
            ach.add_alt(group(
                Team(team_id).get_starting_worm_count() == player_worms,
                Team(team_id ^ 1).get_starting_worm_count() == enemy_worms,
                Team(team_id).get_handicap() == 0,
                Team(team_id ^ 1).get_handicap() == 0,
                team.is_ai_controlled == 0,
                enemy_team.skill >= skill,
                trigger(team_persist.on_round_win()),
            ))
