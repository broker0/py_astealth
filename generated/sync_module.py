###################################################################
# This file was generated automatically. Do not edit it manually! #
###################################################################


from py_astealth.stealth_types import *
from py_astealth.stealth_structs import *
from py_astealth.stealth_enums import *
from datetime import datetime


def AddChatUserIgnore(UserName: str) -> None: pass
def AddFigure(Figure: MapFigure) -> int: pass
def AddGumpIgnoreByID(GumpID: int) -> None: pass
def AddGumpIgnoreBySerial(Serial: int) -> None: pass
def AddJournalIgnore(Str: str) -> None: pass
def AddToJournal(Text: str) -> None: pass
def AddToSystemJournal(Text: str) -> None: pass
def AddToSystemJournalEx(Text: str, TextColor: int, BgColor: int, FontSize: int, FontName: str) -> None: pass
def Alarm() -> None: pass
def Armor() -> int: pass
def Attack(ObjID: int) -> None: pass
def AutoBuy(ItemType: int, ItemColor: int, Quantity: int) -> None: pass
def AutoBuyEx(ItemType: int, ItemColor: int, Quantity: int, Price: int, Name: str) -> None: pass
def AutoMenu(MenuCaption: str, ElementCaption: str) -> None: pass
def AutoSell(ItemType: int, ItemColor: int, Quantity: int) -> None: pass
def Backpack() -> int: pass
def BandageSelf() -> None: pass
def BookClearText() -> None: pass
def BookGetPageText(Page: int) -> str: pass
def BookRequestPage(Page: int) -> None: pass
def BookSetHeader(Title: str, Author: str) -> None: pass
def BookSetPageText(Page: int, Text: str) -> None: pass
def BookSetText(Text: str) -> None: pass
def Bow() -> None: pass
def CancelMenu() -> None: pass
def CancelTarget() -> None: pass
def CancelTrade(TradeNum: int) -> bool: pass
def CancelWaitTarget() -> None: pass
def Cast(SpellID: int) -> None: pass
def ChangeProfile(Name: str) -> int: pass
def ChangeProfileEx(ProfileName: str, ShardName: str, CharName: str) -> int: pass
def CharName() -> str: pass
def CheckLOS(Xfrom: int, Yfrom: int, Zfrom: int, Xto: int, Yto: int, Zto: int, WorldNum: int, CheckType: int, Options: int) -> bool: pass
def CheckLagBegin() -> None: pass
def CheckLagEnd() -> None: pass
def ClearBadLocationList() -> None: pass
def ClearBadObjectList() -> None: pass
def ClearChatUserIgnore() -> None: pass
def ClearContextMenu() -> None: pass
def ClearEventCallback(EventIndex: int) -> None: pass
def ClearFigures() -> None: pass
def ClearGumpsIgnore() -> None: pass
def ClearInfoWindow() -> None: pass
def ClearJournal() -> None: pass
def ClearJournalIgnore() -> None: pass
def ClearShopList() -> None: pass
def ClearSystemJournal() -> None: pass
def ClearUserStatics() -> None: pass
def ClickOnObject(ObjID: int) -> None: pass
def ClientGumpResponse(Serial: int) -> ClientGumpResponse: pass
def ClientGumpResponsePresent(Serial: int) -> bool: pass
def ClientHide(ObjID: int) -> bool: pass
def ClientPrint(Text: str) -> None: pass
def ClientPrintEx(SenderID: int, Color: int, Font: int, Text: str) -> None: pass
def ClientRequestObjectTarget() -> None: pass
def ClientRequestTileTarget() -> None: pass
def ClientTargetResponse() -> TargetInfo: pass
def ClientTargetResponsePresent() -> bool: pass
def CloseClientGump(ID: int) -> None: pass
def CloseClientUIWindow(UIWindowType: int, ID: int) -> None: pass
def CloseMenu() -> None: pass
def CloseSimpleGump(GumpIndex: int) -> None: pass
def ColdResist() -> int: pass
def ConfirmTrade(TradeNum: int) -> None: pass
def Connect() -> None: pass
def Connected() -> bool: pass
def ConnectedTime() -> datetime: pass
def ConsoleEntryReply(Text: str) -> None: pass
def ConsoleEntryUnicodeReply(Text: str) -> None: pass
def ConvertIntegerToFlags(Group: int, Flags: int) -> list[str]: pass
def CreateChar(ProfileName: str, ShardName: str, CharName: str, Gender: bool, Race: int, Strn: int, Dex: int, Int: int, Skill1: str, Skill2: str, Skill3: str, Skill4: str, SkillValue1: int, SkillValue2: int, SkillValue3: int, SkillValue4: int, City: int, Slot: int) -> None: pass
def CreateUserStatic(StaticItem: UserStaticItem, WorldNum: int) -> int: pass
def Dead() -> bool: pass
def Dex() -> int: pass
def Disconnect() -> None: pass
def DisconnectedTime() -> datetime: pass
def DragItem(ObjID: int, Count: int) -> bool: pass
def DropItem(MoveIntoID: int, X: int, Y: int, Z: int) -> bool: pass
def EnergyResist() -> int: pass
def EquipItems(Items: list[int]) -> bool: pass
def EquipItemsSetMacro() -> None: pass
def EquipLastWeapon() -> None: pass
def FillNewWindow(Text: str) -> None: pass
def FindAtCoord(X: int, Y: int) -> int: pass
def FindCount() -> int: pass
def FindFullQuantity() -> int: pass
def FindItem() -> int: pass
def FindNotoriety(ObjType: int, Notoriety: int) -> int: pass
def FindQuantity() -> int: pass
def FindTypeEx(ObjType: int, Color: int, Container: int, InSub: bool) -> int: pass
def FindTypesArrayEx(ObjTypes: list[int], Colors: list[int], Containers: list[int], InSub: bool) -> int: pass
def FireResist() -> int: pass
def FoundedParamID() -> int: pass
def GameServerIPString() -> str: pass
def GetARStatus() -> bool: pass
def GetActiveAbility() -> str: pass
def GetAltName(ObjID: int) -> str: pass
def GetAutoBuyDelay() -> int: pass
def GetAutoSellDelay() -> int: pass
def GetBuffBarInfo() -> list[BuffBarInfo]: pass
def GetCell(X: int, Y: int, WorldNum: int) -> MapCell: pass
def GetCharTitle() -> str: pass
def GetCharsListForShard() -> list[str]: pass
def GetClientVersionInt() -> int: pass
def GetClilocByID(ClilocID: int, Params: list[str]) -> str: pass
def GetColor(ObjID: int) -> int: pass
def GetContent(ObjID: int) -> list[ContentItemData]: pass
def GetContextMenu() -> list[str]: pass
def GetContextMenuRec() -> ContextMenuRec: pass
def GetDex(ObjID: int) -> int: pass
def GetDirection(ObjID: int) -> int: pass
def GetDistance(ObjID: int) -> int: pass
def GetDressSet() -> list[LayerObject]: pass
def GetDressSpeed() -> int: pass
def GetDropCheckCoord() -> bool: pass
def GetDropDelay() -> int: pass
def GetEquipment(MobID: int) -> list[EquippedItemData]: pass
def GetExtInfo() -> ExtendedInfo: pass
def GetFindDistance() -> int: pass
def GetFindInNulPoint() -> bool: pass
def GetFindVertical() -> int: pass
def GetFindedList() -> list[int]: pass
def GetGlobal(GlobalRegion: int, VarName: str) -> str: pass
def GetGumpButtonsDescription(GumpIndex: int) -> list[str]: pass
def GetGumpFullLines(GumpIndex: int) -> list[str]: pass
def GetGumpID(GumpIndex: int) -> int: pass
def GetGumpInfo(GumpIndex: int) -> GumpInfo: pass
def GetGumpSerial(GumpIndex: int) -> int: pass
def GetGumpShortLines(GumpIndex: int) -> list[str]: pass
def GetGumpTextLines(GumpIndex: int) -> list[str]: pass
def GetGumpsCount() -> int: pass
def GetHP(ObjID: int) -> int: pass
def GetIgnoreList() -> list[int]: pass
def GetInt(ObjID: int) -> int: pass
def GetLandTileData(Tile: int) -> LandTileData: pass
def GetLandTilesArray(Xmin: int, Ymin: int, Xmax: int, Ymax: int, WorldNum: int, TileTypes: list[int]) -> list[FoundTile]: pass
def GetLastMenuItems() -> list[str]: pass
def GetLastStepQUsedDoor() -> int: pass
def GetLayer(ObjID: int) -> int: pass
def GetLayerCount(X: int, Y: int, WorldNum: int) -> int: pass
def GetMana(ObjID: int) -> int: pass
def GetMaxHP(ObjID: int) -> int: pass
def GetMaxMana(ObjID: int) -> int: pass
def GetMaxStam(ObjID: int) -> int: pass
def GetMenuItems(Caption: str) -> list[str]: pass
def GetMenuItemsEx(Caption: str) -> list[MenuItem]: pass
def GetMobile(MobID: int) -> MobileData: pass
def GetMobiles() -> list[MobileData]: pass
def GetMoveBetweenTwoCorners() -> bool: pass
def GetMoveCheckStamina() -> int: pass
def GetMoveExitOnDisconnect() -> bool: pass
def GetMoveHeuristicMult() -> int: pass
def GetMoveOpenDoor() -> bool: pass
def GetMoveThroughCorner() -> bool: pass
def GetMoveThroughNPC() -> int: pass
def GetMoveTurnCost() -> int: pass
def GetMoverState() -> MoverState: pass
def GetMultiAllParts(MultiID: int) -> list[MultiPart]: pass
def GetMultiPartsAtPosition(X: int, Y: int) -> list[MultiPart]: pass
def GetMultis() -> list[Multi]: pass
def GetName(ObjID: int) -> str: pass
def GetNextStepZ(CurrX: int, CurrY: int, DestX: int, DestY: int, WorldNum: int, CurrZ: int) -> int: pass
def GetNotoriety(ObjID: int) -> int: pass
def GetNow() -> datetime: pass
def GetNowUnix() -> int: pass
def GetParent(ObjID: int) -> int: pass
def GetPathArray(Xdst: int, Ydst: int, Optimized: bool, Accuracy: int) -> list[WorldPoint]: pass
def GetPathArray3D(StartX: int, StartY: int, StartZ: int, FinishX: int, FinishY: int, FinishZ: int, WorldNum: int, AccuracyXY: int, AccuracyZ: int, Run: bool) -> list[WorldPoint]: pass
def GetPauseScriptOnDisconnectStatus() -> bool: pass
def GetPickupedItem() -> int: pass
def GetPlayerStatusText(ObjID: int) -> str: pass
def GetPrice(ObjID: int) -> int: pass
def GetQuantity(ObjID: int) -> int: pass
def GetQuestArrow() -> Point: pass
def GetRunMountTimer() -> int: pass
def GetRunUnmountTimer() -> int: pass
def GetScriptCount() -> int: pass
def GetScriptName(ScriptIndex: int) -> str: pass
def GetScriptParams() -> int: pass
def GetScriptPath(ScriptIndex: int) -> str: pass
def GetScriptState(ScriptIndex: int) -> int: pass
def GetScriptsList() -> list[ScriptInfo]: pass
def GetShardPath() -> str: pass
def GetShopList() -> list[str]: pass
def GetShowIPCExceptionWindow() -> bool: pass
def GetSilentMode() -> bool: pass
def GetSkillCap(SkillID: int) -> float: pass
def GetSkillCurrentValue(SkillID: int) -> float: pass
def GetSkillID(SkillName: str) -> int: pass
def GetSkillLockState(SkillID: int) -> int: pass
def GetSkillValue(SkillID: int) -> float: pass
def GetStam(ObjID: int) -> int: pass
def GetStatLockState(statNum: int) -> int: pass
def GetStaticArtBitmap(ObjType: int, Hue: int) -> list[int]: pass
def GetStaticTileData(Tile: int) -> StaticTileData: pass
def GetStaticTilesArray(Xmin: int, Ymin: int, Xmax: int, Ymax: int, WorldNum: int, TileTypes: list[int]) -> list[FoundTile]: pass
def GetStealthInfo() -> AboutData: pass
def GetStealthProfilePath() -> str: pass
def GetStr(ObjID: int) -> int: pass
def GetSurfaceZ(X: int, Y: int, WorldNum: int) -> int: pass
def GetTileFlags(Group: int, Tile: int) -> int: pass
def GetTitle(ObjID: int) -> str: pass
def GetTooltip(ObjID: int) -> str: pass
def GetTooltipRec(ObjID: int) -> list[ClilocRec]: pass
def GetTradeContainer(TradeNum: int, Num: int) -> int: pass
def GetTradeOpponent(TradeNum: int) -> int: pass
def GetTradeOpponentName(TradeNum: int) -> str: pass
def GetType(ObjID: int) -> int: pass
def GetUserStatic(StaticID: int) -> tuple[bool, UserStaticItem, int]: pass
def GetUserStaticsHigh() -> int: pass
def GetWalkMountTimer() -> int: pass
def GetWalkUnmountTimer() -> int: pass
def GetWorldItem(ObjID: int) -> WorldItemData: pass
def GetWorldItems() -> list[WorldItemData]: pass
def GetX(ObjID: int) -> int: pass
def GetY(ObjID: int) -> int: pass
def GetZ(ObjID: int) -> int: pass
def GlobalChatActiveChannel() -> str: pass
def GlobalChatChannelsList() -> list[str]: pass
def GlobalChatJoinChannel(ChName: str) -> None: pass
def GlobalChatLeaveChannel() -> None: pass
def GlobalChatSendMsg(MsgText: str) -> None: pass
def Gold() -> int: pass
def GumpAutoCheckBox(CheckBoxID: int, Value: int) -> None: pass
def GumpAutoRadiobutton(RadiobuttonID: int, Value: int) -> None: pass
def GumpAutoTextEntry(TextEntryID: int, Value: str) -> None: pass
def HTTP_Body() -> str: pass
def HTTP_Get(URL: str) -> None: pass
def HTTP_Header() -> str: pass
def HTTP_Post(URL: str, PostData: str) -> str: pass
def HelpRequest() -> None: pass
def Hidden() -> bool: pass
def HighJournal() -> int: pass
def Ignore(ObjID: int) -> None: pass
def IgnoreOff(ObjID: int) -> None: pass
def IgnoreReset() -> None: pass
def InJournal(Str: str) -> int: pass
def InJournalBetweenTimes(Str: str, TimeBegin: datetime, TimeEnd: datetime) -> int: pass
def InParty() -> bool: pass
def Int() -> int: pass
def InviteToParty(ObjID: int) -> None: pass
def IsActiveSpellAbility(SpellID: int) -> bool: pass
def IsCheckLagEnd() -> bool: pass
def IsContainer(ObjID: int) -> bool: pass
def IsDead(ObjID: int) -> bool: pass
def IsFemale(ObjID: int) -> bool: pass
def IsGumpCanBeClosed(GumpIndex: int) -> bool: pass
def IsHidden(ObjID: int) -> bool: pass
def IsHouse(ObjID: int) -> bool: pass
def IsMovable(ObjID: int) -> bool: pass
def IsNPC(ObjID: int) -> bool: pass
def IsObjectExists(ObjID: int) -> bool: pass
def IsParalyzed(ObjID: int) -> bool: pass
def IsPoisoned(ObjID: int) -> bool: pass
def IsRunning(ObjID: int) -> bool: pass
def IsTrade() -> bool: pass
def IsWaitTargetActive() -> bool: pass
def IsWarMode(ObjID: int) -> bool: pass
def IsWorldCellPassable(CurrX: int, CurrY: int, CurrZ: int, DestX: int, DestY: int, WorldNum: int) -> tuple[bool, int]: pass
def IsYellowHits(ObjID: int) -> bool: pass
def Journal(StringIndex: int) -> str: pass
def LastAttack() -> int: pass
def LastContainer() -> int: pass
def LastJournalMessage() -> str: pass
def LastObject() -> int: pass
def LastStatus() -> int: pass
def LastTarget() -> int: pass
def Life() -> int: pass
def LineCount() -> int: pass
def LineID() -> int: pass
def LineIndex() -> int: pass
def LineMsgType() -> int: pass
def LineName() -> str: pass
def LineTextColor() -> int: pass
def LineTextFont() -> int: pass
def LineTime() -> datetime: pass
def LineType() -> int: pass
def LowJournal() -> int: pass
def Luck() -> int: pass
def Mana() -> int: pass
def MaxLife() -> int: pass
def MaxMana() -> int: pass
def MaxPets() -> int: pass
def MaxStam() -> int: pass
def MaxWeight() -> int: pass
def MenuHookPresent() -> bool: pass
def MenuPresent() -> bool: pass
def MessengerGetConnected(MesID: int) -> bool: pass
def MessengerGetName(MesID: int) -> str: pass
def MessengerGetToken(MesID: int) -> str: pass
def MessengerSendMessage(MesID: int, Msg: str, UserID: str) -> None: pass
def MessengerSetConnected(MesID: int, Value: bool) -> None: pass
def MessengerSetToken(MesID: int, Value: str) -> None: pass
def MobileCanBeRenamed(MobID: int) -> bool: pass
def MoveXY(Xdst: int, Ydst: int, Optimized: bool, Accuracy: int, Running: bool) -> bool: pass
def MoveXYZ(Xdst: int, Ydst: int, Zdst: int, AccuracyXY: int, AccuracyZ: int, Running: bool) -> bool: pass
def MoverStop() -> None: pass
def NumGumpButton(GumpIndex: int, Value: int) -> bool: pass
def NumGumpCheckBox(GumpIndex: int, CBID: int, Value: int) -> bool: pass
def NumGumpRadiobutton(GumpIndex: int, RadiobuttonID: int, Value: int) -> bool: pass
def NumGumpTextEntry(GumpIndex: int, TextEntryID: int, Value: str) -> bool: pass
def ObjAtLayerEx(Layer: int, ObjID: int) -> int: pass
def OpenDoor() -> None: pass
def Paralyzed() -> bool: pass
def PartyAcceptInvite() -> None: pass
def PartyCanLootMe(Value: bool) -> None: pass
def PartyDeclineInvite() -> None: pass
def PartyLeave() -> None: pass
def PartyMembersList() -> list[int]: pass
def PartyPrivateMessageTo(ObjID: int, Msg: str) -> None: pass
def PartySay(Msg: str) -> None: pass
def PauseResumeSelScript(ScriptIndex: int) -> None: pass
def PetsCurrent() -> int: pass
def PoisonResist() -> int: pass
def Poisoned() -> bool: pass
def PredictedDirection() -> int: pass
def PredictedX() -> int: pass
def PredictedY() -> int: pass
def PredictedZ() -> int: pass
def ProfileName() -> str: pass
def ProfileShardName() -> str: pass
def ProxyIP() -> str: pass
def ProxyPort() -> int: pass
def QuestRequest() -> None: pass
def Race() -> int: pass
def ReadStaticsXY(X: int, Y: int, WorldNum: int) -> list[StaticItemRealXY]: pass
def RemoveFigure(FigureID: int) -> bool: pass
def RemoveFromParty(ObjID: int) -> None: pass
def RemoveUserStatic(StaticID: int) -> bool: pass
def RenameMobile(MobID: int, NewName: str) -> None: pass
def ReqVirtuesGump() -> None: pass
def RequestContextMenu(ObjID: int) -> None: pass
def RequestStats(ObjID: int) -> None: pass
def Salute() -> None: pass
def Self() -> int: pass
def SendGumpToClient(Gump: GumpInfo) -> int: pass
def SetARExtParams(ShardName: str, CharName: str, UseAtEveryConnect: bool) -> None: pass
def SetARStatus(Value: bool) -> None: pass
def SetAutoBuyDelay(Value: int) -> None: pass
def SetAutoSellDelay(Value: int) -> None: pass
def SetBadLocation(X: int, Y: int) -> None: pass
def SetBadObject(ObjType: int, Color: int, Radius: int) -> None: pass
def SetCatchBag(ObjID: int) -> int: pass
def SetContextMenuHook(MenuID: int, EntryNumber: int) -> None: pass
def SetDress() -> None: pass
def SetDressSpeed(Value: int) -> None: pass
def SetDropCheckCoord(Value: bool) -> None: pass
def SetDropDelay(Value: int) -> None: pass
def SetEventCallback(EventIndex: int) -> None: pass
def SetFindDistance(Value: int) -> None: pass
def SetFindInNulPoint(Value: bool) -> None: pass
def SetFindVertical(Value: int) -> None: pass
def SetGlobal(GlobalRegion: int, VarName: str, VarValue: str) -> None: pass
def SetGoodLocation(X: int, Y: int) -> None: pass
def SetJournalLine(StringIndex: int, Text: str) -> None: pass
def SetMoveBetweenTwoCorners(Value: bool) -> None: pass
def SetMoveCheckStamina(Value: int) -> None: pass
def SetMoveExitOnDisconnect(Value: bool) -> None: pass
def SetMoveHeuristicMult(Value: int) -> None: pass
def SetMoveOpenDoor(Value: bool) -> None: pass
def SetMoveThroughCorner(Value: bool) -> None: pass
def SetMoveThroughNPC(Value: int) -> None: pass
def SetMoveTurnCost(Value: int) -> None: pass
def SetPauseScriptOnDisconnectStatus(Value: bool) -> None: pass
def SetPickupedItem(ObjID: int) -> None: pass
def SetRunMountTimer(Value: int) -> None: pass
def SetRunUnmountTimer(Value: int) -> None: pass
def SetScriptName(ScriptIndex: int, Value: str) -> None: pass
def SetShowIPCExceptionWindow(Value: bool) -> None: pass
def SetSilentMode(Value: bool) -> None: pass
def SetSkillLockState(SkillID: int, skillState: int) -> None: pass
def SetStatState(statNum: int, statState: int) -> None: pass
def SetWalkMountTimer(Value: int) -> None: pass
def SetWalkUnmountTimer(Value: int) -> None: pass
def SetWarMode(Value: bool) -> None: pass
def Sex() -> int: pass
def ShardName() -> str: pass
def Stam() -> int: pass
def StartScript(ScriptPath: str) -> int: pass
def StealthPath() -> str: pass
def Step(Direction: int, Running: bool) -> int: pass
def StepQ(Direction: int, Running: bool) -> int: pass
def StopAllScripts() -> None: pass
def StopScript(ScriptIndex: int) -> None: pass
def Str() -> int: pass
def TargetByResource(ObjID: int, Resource: int) -> None: pass
def TargetID() -> int: pass
def TargetToObject(ObjID: int) -> None: pass
def TargetToTile(Tile: int, X: int, Y: int, Z: int) -> None: pass
def TargetToXYZ(X: int, Y: int, Z: int) -> None: pass
def ToggleFly() -> None: pass
def TradeCheck(TradeNum: int, Num: int) -> bool: pass
def TradeCount() -> int: pass
def TryStep(Direction: int, Running: bool) -> StepResult: pass
def UOSay(Text: str) -> None: pass
def UOSayColor(Text: str, Color: int) -> None: pass
def UnequipItems(Items: list[int]) -> bool: pass
def UnequipItemsSetMacro() -> None: pass
def UnsetCatchBag() -> None: pass
def UpdateFigure(FigureID: int, Figure: MapFigure) -> bool: pass
def UseFromGround(ObjType: int, Color: int) -> int: pass
def UseItemOnMobile(ItemSerial: int, TargetSerial: int) -> None: pass
def UseObject(ObjID: int) -> None: pass
def UseOtherPaperdollScroll(ObjID: int) -> None: pass
def UsePrimaryAbility() -> None: pass
def UseProxy() -> bool: pass
def UseSecondaryAbility() -> None: pass
def UseSelfPaperdollScroll() -> None: pass
def UseSkill(SkillID: int) -> None: pass
def UseType(ObjType: int, Color: int) -> int: pass
def UseVirtue(VirtueID: int) -> None: pass
def WaitGump(Value: int) -> None: pass
def WaitMenu(MenuCaption: str, ElementCaption: str) -> None: pass
def WaitTargetGround(ObjType: int) -> None: pass
def WaitTargetLast() -> None: pass
def WaitTargetObject(ObjID: int) -> None: pass
def WaitTargetSelf() -> None: pass
def WaitTargetTile(Tile: int, X: int, Y: int, Z: int) -> None: pass
def WaitTargetType(ObjType: int) -> None: pass
def WaitTargetXYZ(X: int, Y: int, Z: int) -> None: pass
def WaitTextEntry(Value: str) -> None: pass
def WarTargetID() -> int: pass
def WearItem(Layer: int, ObjID: int) -> bool: pass
def Weight() -> int: pass
def WorldNum() -> int: pass
def _ErrorReportCallback(Error: str) -> None: pass
def _EventCallback(EventId: int, Arguments: tuple) -> None: pass
def _FunctionResultCallback(CallId: int, Result: bytes) -> None: pass
def _LangVersion(Lang: int, Major: int, Minor: int, Revision: int, Build: int) -> None: pass
def _RequestPort(GroupId: int, ProfileName: str) -> tuple[int, int]: pass
def _ScriptPath(ScriptName: str) -> None: pass
def _ScriptPathCallback() -> None: pass
def _ScriptPauseCallback() -> None: pass
def _ScriptResumeCallback() -> None: pass
def _SelectProfile(ProfileName: str) -> None: pass
def _StopScriptCallback() -> None: pass


__all__ = [
    "AddChatUserIgnore",
    "AddFigure",
    "AddGumpIgnoreByID",
    "AddGumpIgnoreBySerial",
    "AddJournalIgnore",
    "AddToJournal",
    "AddToSystemJournal",
    "AddToSystemJournalEx",
    "Alarm",
    "Armor",
    "Attack",
    "AutoBuy",
    "AutoBuyEx",
    "AutoMenu",
    "AutoSell",
    "Backpack",
    "BandageSelf",
    "BookClearText",
    "BookGetPageText",
    "BookRequestPage",
    "BookSetHeader",
    "BookSetPageText",
    "BookSetText",
    "Bow",
    "CancelMenu",
    "CancelTarget",
    "CancelTrade",
    "CancelWaitTarget",
    "Cast",
    "ChangeProfile",
    "ChangeProfileEx",
    "CharName",
    "CheckLOS",
    "CheckLagBegin",
    "CheckLagEnd",
    "ClearBadLocationList",
    "ClearBadObjectList",
    "ClearChatUserIgnore",
    "ClearContextMenu",
    "ClearEventCallback",
    "ClearFigures",
    "ClearGumpsIgnore",
    "ClearInfoWindow",
    "ClearJournal",
    "ClearJournalIgnore",
    "ClearShopList",
    "ClearSystemJournal",
    "ClearUserStatics",
    "ClickOnObject",
    "ClientGumpResponse",
    "ClientGumpResponsePresent",
    "ClientHide",
    "ClientPrint",
    "ClientPrintEx",
    "ClientRequestObjectTarget",
    "ClientRequestTileTarget",
    "ClientTargetResponse",
    "ClientTargetResponsePresent",
    "CloseClientGump",
    "CloseClientUIWindow",
    "CloseMenu",
    "CloseSimpleGump",
    "ColdResist",
    "ConfirmTrade",
    "Connect",
    "Connected",
    "ConnectedTime",
    "ConsoleEntryReply",
    "ConsoleEntryUnicodeReply",
    "ConvertIntegerToFlags",
    "CreateChar",
    "CreateUserStatic",
    "Dead",
    "Dex",
    "Disconnect",
    "DisconnectedTime",
    "DragItem",
    "DropItem",
    "EnergyResist",
    "EquipItems",
    "EquipItemsSetMacro",
    "EquipLastWeapon",
    "FillNewWindow",
    "FindAtCoord",
    "FindCount",
    "FindFullQuantity",
    "FindItem",
    "FindNotoriety",
    "FindQuantity",
    "FindTypeEx",
    "FindTypesArrayEx",
    "FireResist",
    "FoundedParamID",
    "GameServerIPString",
    "GetARStatus",
    "GetActiveAbility",
    "GetAltName",
    "GetAutoBuyDelay",
    "GetAutoSellDelay",
    "GetBuffBarInfo",
    "GetCell",
    "GetCharTitle",
    "GetCharsListForShard",
    "GetClientVersionInt",
    "GetClilocByID",
    "GetColor",
    "GetContent",
    "GetContextMenu",
    "GetContextMenuRec",
    "GetDex",
    "GetDirection",
    "GetDistance",
    "GetDressSet",
    "GetDressSpeed",
    "GetDropCheckCoord",
    "GetDropDelay",
    "GetEquipment",
    "GetExtInfo",
    "GetFindDistance",
    "GetFindInNulPoint",
    "GetFindVertical",
    "GetFindedList",
    "GetGlobal",
    "GetGumpButtonsDescription",
    "GetGumpFullLines",
    "GetGumpID",
    "GetGumpInfo",
    "GetGumpSerial",
    "GetGumpShortLines",
    "GetGumpTextLines",
    "GetGumpsCount",
    "GetHP",
    "GetIgnoreList",
    "GetInt",
    "GetLandTileData",
    "GetLandTilesArray",
    "GetLastMenuItems",
    "GetLastStepQUsedDoor",
    "GetLayer",
    "GetLayerCount",
    "GetMana",
    "GetMaxHP",
    "GetMaxMana",
    "GetMaxStam",
    "GetMenuItems",
    "GetMenuItemsEx",
    "GetMobile",
    "GetMobiles",
    "GetMoveBetweenTwoCorners",
    "GetMoveCheckStamina",
    "GetMoveExitOnDisconnect",
    "GetMoveHeuristicMult",
    "GetMoveOpenDoor",
    "GetMoveThroughCorner",
    "GetMoveThroughNPC",
    "GetMoveTurnCost",
    "GetMoverState",
    "GetMultiAllParts",
    "GetMultiPartsAtPosition",
    "GetMultis",
    "GetName",
    "GetNextStepZ",
    "GetNotoriety",
    "GetNow",
    "GetNowUnix",
    "GetParent",
    "GetPathArray",
    "GetPathArray3D",
    "GetPauseScriptOnDisconnectStatus",
    "GetPickupedItem",
    "GetPlayerStatusText",
    "GetPrice",
    "GetQuantity",
    "GetQuestArrow",
    "GetRunMountTimer",
    "GetRunUnmountTimer",
    "GetScriptCount",
    "GetScriptName",
    "GetScriptParams",
    "GetScriptPath",
    "GetScriptState",
    "GetScriptsList",
    "GetShardPath",
    "GetShopList",
    "GetShowIPCExceptionWindow",
    "GetSilentMode",
    "GetSkillCap",
    "GetSkillCurrentValue",
    "GetSkillID",
    "GetSkillLockState",
    "GetSkillValue",
    "GetStam",
    "GetStatLockState",
    "GetStaticArtBitmap",
    "GetStaticTileData",
    "GetStaticTilesArray",
    "GetStealthInfo",
    "GetStealthProfilePath",
    "GetStr",
    "GetSurfaceZ",
    "GetTileFlags",
    "GetTitle",
    "GetTooltip",
    "GetTooltipRec",
    "GetTradeContainer",
    "GetTradeOpponent",
    "GetTradeOpponentName",
    "GetType",
    "GetUserStatic",
    "GetUserStaticsHigh",
    "GetWalkMountTimer",
    "GetWalkUnmountTimer",
    "GetWorldItem",
    "GetWorldItems",
    "GetX",
    "GetY",
    "GetZ",
    "GlobalChatActiveChannel",
    "GlobalChatChannelsList",
    "GlobalChatJoinChannel",
    "GlobalChatLeaveChannel",
    "GlobalChatSendMsg",
    "Gold",
    "GumpAutoCheckBox",
    "GumpAutoRadiobutton",
    "GumpAutoTextEntry",
    "HTTP_Body",
    "HTTP_Get",
    "HTTP_Header",
    "HTTP_Post",
    "HelpRequest",
    "Hidden",
    "HighJournal",
    "Ignore",
    "IgnoreOff",
    "IgnoreReset",
    "InJournal",
    "InJournalBetweenTimes",
    "InParty",
    "Int",
    "InviteToParty",
    "IsActiveSpellAbility",
    "IsCheckLagEnd",
    "IsContainer",
    "IsDead",
    "IsFemale",
    "IsGumpCanBeClosed",
    "IsHidden",
    "IsHouse",
    "IsMovable",
    "IsNPC",
    "IsObjectExists",
    "IsParalyzed",
    "IsPoisoned",
    "IsRunning",
    "IsTrade",
    "IsWaitTargetActive",
    "IsWarMode",
    "IsWorldCellPassable",
    "IsYellowHits",
    "Journal",
    "LastAttack",
    "LastContainer",
    "LastJournalMessage",
    "LastObject",
    "LastStatus",
    "LastTarget",
    "Life",
    "LineCount",
    "LineID",
    "LineIndex",
    "LineMsgType",
    "LineName",
    "LineTextColor",
    "LineTextFont",
    "LineTime",
    "LineType",
    "LowJournal",
    "Luck",
    "Mana",
    "MaxLife",
    "MaxMana",
    "MaxPets",
    "MaxStam",
    "MaxWeight",
    "MenuHookPresent",
    "MenuPresent",
    "MessengerGetConnected",
    "MessengerGetName",
    "MessengerGetToken",
    "MessengerSendMessage",
    "MessengerSetConnected",
    "MessengerSetToken",
    "MobileCanBeRenamed",
    "MoveXY",
    "MoveXYZ",
    "MoverStop",
    "NumGumpButton",
    "NumGumpCheckBox",
    "NumGumpRadiobutton",
    "NumGumpTextEntry",
    "ObjAtLayerEx",
    "OpenDoor",
    "Paralyzed",
    "PartyAcceptInvite",
    "PartyCanLootMe",
    "PartyDeclineInvite",
    "PartyLeave",
    "PartyMembersList",
    "PartyPrivateMessageTo",
    "PartySay",
    "PauseResumeSelScript",
    "PetsCurrent",
    "PoisonResist",
    "Poisoned",
    "PredictedDirection",
    "PredictedX",
    "PredictedY",
    "PredictedZ",
    "ProfileName",
    "ProfileShardName",
    "ProxyIP",
    "ProxyPort",
    "QuestRequest",
    "Race",
    "ReadStaticsXY",
    "RemoveFigure",
    "RemoveFromParty",
    "RemoveUserStatic",
    "RenameMobile",
    "ReqVirtuesGump",
    "RequestContextMenu",
    "RequestStats",
    "Salute",
    "Self",
    "SendGumpToClient",
    "SetARExtParams",
    "SetARStatus",
    "SetAutoBuyDelay",
    "SetAutoSellDelay",
    "SetBadLocation",
    "SetBadObject",
    "SetCatchBag",
    "SetContextMenuHook",
    "SetDress",
    "SetDressSpeed",
    "SetDropCheckCoord",
    "SetDropDelay",
    "SetEventCallback",
    "SetFindDistance",
    "SetFindInNulPoint",
    "SetFindVertical",
    "SetGlobal",
    "SetGoodLocation",
    "SetJournalLine",
    "SetMoveBetweenTwoCorners",
    "SetMoveCheckStamina",
    "SetMoveExitOnDisconnect",
    "SetMoveHeuristicMult",
    "SetMoveOpenDoor",
    "SetMoveThroughCorner",
    "SetMoveThroughNPC",
    "SetMoveTurnCost",
    "SetPauseScriptOnDisconnectStatus",
    "SetPickupedItem",
    "SetRunMountTimer",
    "SetRunUnmountTimer",
    "SetScriptName",
    "SetShowIPCExceptionWindow",
    "SetSilentMode",
    "SetSkillLockState",
    "SetStatState",
    "SetWalkMountTimer",
    "SetWalkUnmountTimer",
    "SetWarMode",
    "Sex",
    "ShardName",
    "Stam",
    "StartScript",
    "StealthPath",
    "Step",
    "StepQ",
    "StopAllScripts",
    "StopScript",
    "Str",
    "TargetByResource",
    "TargetID",
    "TargetToObject",
    "TargetToTile",
    "TargetToXYZ",
    "ToggleFly",
    "TradeCheck",
    "TradeCount",
    "TryStep",
    "UOSay",
    "UOSayColor",
    "UnequipItems",
    "UnequipItemsSetMacro",
    "UnsetCatchBag",
    "UpdateFigure",
    "UseFromGround",
    "UseItemOnMobile",
    "UseObject",
    "UseOtherPaperdollScroll",
    "UsePrimaryAbility",
    "UseProxy",
    "UseSecondaryAbility",
    "UseSelfPaperdollScroll",
    "UseSkill",
    "UseType",
    "UseVirtue",
    "WaitGump",
    "WaitMenu",
    "WaitTargetGround",
    "WaitTargetLast",
    "WaitTargetObject",
    "WaitTargetSelf",
    "WaitTargetTile",
    "WaitTargetType",
    "WaitTargetXYZ",
    "WaitTextEntry",
    "WarTargetID",
    "WearItem",
    "Weight",
    "WorldNum",
    "_ErrorReportCallback",
    "_EventCallback",
    "_FunctionResultCallback",
    "_LangVersion",
    "_RequestPort",
    "_ScriptPath",
    "_ScriptPathCallback",
    "_ScriptPauseCallback",
    "_ScriptResumeCallback",
    "_SelectProfile",
    "_StopScriptCallback",
]
