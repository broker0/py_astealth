from dataclasses import dataclass
from datetime import datetime
from typing import Any, Dict, Type

from py_astealth.stealth_enums import EventType


@dataclass
class StealthEvent:
    """
    Base class for all Stealth events.
    Stored arguments in 'arguments' list for backward compatibility.
    """
    id: EventType
    arguments: list[Any]


@dataclass
class SpeechEvent(StealthEvent):
    text: str
    sender_name: str
    serial: int


@dataclass
class ClilocSpeechEvent(StealthEvent):
    serial: int
    sender_name: str
    cliloc_id: int
    text: str


@dataclass
class ItemInfoEvent(StealthEvent):
    serial: int


@dataclass
class AddItemToContainerEvent(StealthEvent):
    serial: int
    container_serial: int


@dataclass
class AddMultipleItemsInContEvent(StealthEvent):
    container_serial: int


@dataclass
class ItemDeletedEvent(StealthEvent):
    serial: int


@dataclass
class DrawObjectEvent(StealthEvent):
    serial: int


@dataclass
class RejectMoveItemEvent(StealthEvent):
    reason: int


@dataclass
class DrawContainerEvent(StealthEvent):
    serial: int
    graphic_id: int


@dataclass
class IncomingGumpEvent(StealthEvent):
    serial: int
    gump_id: int
    x: int
    y: int


@dataclass
class MenuEvent(StealthEvent):
    serial: int
    menu_id: int


@dataclass
class ContextMenuEvent(StealthEvent):
    serial: int


@dataclass
class ClientGumpReplyEvent(StealthEvent):
    serial: int
    gump_id: int
    button_id: int


@dataclass
class SoundEvent(StealthEvent):
    sound_id: int
    x: int
    y: int
    z: int


@dataclass
class CharAnimationEvent(StealthEvent):
    serial: int
    action: int


@dataclass
class MoveRejectionEvent(StealthEvent):
    x_src: int
    y_src: int
    direction: int
    x_dst: int
    y_dst: int


@dataclass
class GraphicalEffectEvent(StealthEvent):
    src_id: int
    src_x: int
    src_y: int
    src_z: int
    dst_id: int
    dst_x: int
    dst_y: int
    dst_z: int
    effect_type: int
    item_id: int
    fixed_dir: int
    speed: int = 0
    duration: int = 0


@dataclass
class TargetEvent(StealthEvent):
    target_type: int
    cursor_id: int
    cursor_type: int


@dataclass
class WorldChangedEvent(StealthEvent):
    world_num: int


@dataclass
class ConnectedEvent(StealthEvent):
    reason: int  # 0 user, 1 script, 2 auto (Stealth itself)
    event_time: datetime


@dataclass
class DisconnectedEvent(StealthEvent):
    reason: int  # 0 user, 1 script, 2 auto (Stealth itself), 3 network
    event_time: datetime


@dataclass
class MoveAckEvent(StealthEvent):
    x: int
    y: int
    z: int
    dir: int


class EventFactory:

    _registry: Dict[EventType, Type[StealthEvent]] = {
        EventType.EvSpeech: SpeechEvent,
        EventType.EvClilocSpeech: ClilocSpeechEvent,
        EventType.EvItemInfo: ItemInfoEvent,
        EventType.EvAddItemToContainer: AddItemToContainerEvent,
        EventType.EvAddMultipleItemsInCont: AddMultipleItemsInContEvent,
        EventType.EvItemDeleted: ItemDeletedEvent,
        EventType.EvRejectMoveItem: RejectMoveItemEvent,
        EventType.EvDrawObject: DrawObjectEvent,
        EventType.EvDrawContainer: DrawContainerEvent,
        EventType.EvIncomingGump: IncomingGumpEvent,
        EventType.EvMenu: MenuEvent,
        EventType.EvContextMenu: ContextMenuEvent,
        EventType.EvClientGumpReply: ClientGumpReplyEvent,
        EventType.EvSound: SoundEvent,
        EventType.EvCharAnimation: CharAnimationEvent,
        EventType.EvMoveRejection: MoveRejectionEvent,
        EventType.EvGraphicalEffect: GraphicalEffectEvent,
        EventType.EvTarget: TargetEvent,
        EventType.EvWorldChanged: WorldChangedEvent,
        EventType.EvConnected: ConnectedEvent,
        EventType.EvDisconnected: DisconnectedEvent,
        EventType.EvMoveAck: MoveAckEvent
    }

    @classmethod
    def create(cls, event_id: int, arguments: list) -> StealthEvent:
        event_type = EventType(event_id)
        event_cls = cls._registry.get(event_type)
        
        if event_cls:
            try:
                # Unpack arguments directly into the constructor.
                # Constructor signature: cls(id, arguments, *subclass_fields)
                return event_cls(event_type, arguments, *arguments)
            except (TypeError, ValueError, IndexError):
                # Fallback if arguments don't match the signature
                return StealthEvent(id=event_type, arguments=arguments)
        
        return StealthEvent(id=event_type, arguments=arguments)
