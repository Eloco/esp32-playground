"""Bucket a build into what it is *for*.

Only the title and summary are inspected. GitHub topics are deliberately ignored:
every ESP32 repo carries esp32/wifi/iot, so topics would tag all of them "Radio".
"""
from __future__ import annotations

import re

# key, (en, zh, ar, ru), keywords
CATEGORIES = [
    ("systems", ("Systems & Ports", "系统与移植", "الأنظمة والنقل", "Системы и порты"),
     ["linux", "kernel", "kolibrios", "operating system", "os", "bare metal", "rtos",
      "alpine", "firmware rewrite", "bootloader", "microkernel", "unikernel",
      "移植", "内核", "裸机", "操作系统", "固件刷写", "операционная система", "ядро", "прошивка", "загрузчик"]),
    ("display", ("Displays & Lights", "屏幕与灯", "الشاشات والإضاءة", "Дисплеи и свет"),
     ["led", "oled", "lcd", "display", "screen", "matrix", "neopixel", "pixel",
      "e-ink", "eink", "segment", "vfd", "clock", "panel", "smart frame", "photo frame",
      "frameos", "dashboard", "infographic",
      "屏幕", "显示屏", "点阵", "灯带", "氛围灯", "时钟", "电子钟", "墨水屏", "段码", "仪表盘", "光效", "дисплей", "экран", "светодиод", "часы", "матрица", "подсветка", "панель"]),
    ("handheld", ("Handhelds & Games", "掌机与游戏", "الأجهزة المحمولة والألعاب", "Портативки и игры"),
     ["handheld", "console", "emulat", "game boy", "tetris", "arcade", "nes", "snes",
      "doom", "quake", "pong", "gamepad", "game console", "pinball",
      "掌机", "游戏机", "街机", "模拟器", "俄罗斯方块", "贪吃蛇", "小游戏", "игровая консоль", "портативная", "эмулятор", "тетрис"]),
    ("retro", ("Retro & Terminals", "复古与终端", "الريترو والطرفيات", "Ретро и терминалы"),
     ["retro", "c64", "amiga", "apple ii", "spectrum", "bbc", "dos", "terminal",
      "vt100", "cyberdeck", "telex", "teletype", "vintage",
      "复古", "终端", "打字机", "怀旧", "老式", "ретро", "терминал", "винтаж"]),
    ("audio", ("Audio & Synth", "音频与合成器", "الصوت والموسيقى", "Аудио и синтезаторы"),
     ["audio", "synth", "midi", "speaker", "music", "sound", "dac", "amplifier",
      "voice", "tone", "sampler", "drum machine",
      "音频", "音响", "音箱", "合成器", "音乐", "喇叭", "麦克风", "录音", "播放器", "语音", "аудио", "синтезатор", "динамик", "музыка", "звук", "усилитель"]),
    ("radio", ("Radio & Comms", "无线与通信", "الراديو والاتصالات", "Радио и связь"),
     ["lora", "meshtastic", "wifi", "wi-fi", "bluetooth", "ble", "mesh", "sdr", "radio",
      "nrf", "zigbee", "thread", "mqtt", "sniffer", "wardriv", "pager", "ham", "vpn",
      "tailscale", "gateway", "network", "antenna", "rf", "nfc", "ir remote", "aprs",
      "无线", "通信", "网关", "天线", "射频", "对讲", "蓝牙", "组网", "路由", "远程", "радио", "антенна", "шлюз", "передатчик", "приёмник"]),
    ("robot", ("Robots & Motion", "机器人与运动", "الروبوتات والحركة", "Роботы и движение"),
     ["robot", "servo", "stepper", "motor", "drone", "rover", "arm", "cnc", "plotter",
      "gimbal", "pet", "companion", "legged", "humanoid",
      "机器人", "舵机", "步进", "电机", "无人机", "机械臂", "小车", "云台", "机械", "робот", "сервопривод", "двигатель", "дрон", "манипулятор", "ровер"]),
    ("home", ("Home & Environment", "家居与环境", "المنزل والبيئة", "Дом и среда"),
     ["home assistant", "esphome", "thermostat", "aircon", "ac ", "weather", "sensor",
      "plant", "irrigation", "garage", "doorbell", "power meter", "solar", "air quality",
      "hvac", "greenhouse", "shade", "standing desk", "energy", "aquarium", "water tank",
      "家居", "智能家居", "温湿度", "天气站", "传感器", "灌溉", "鱼缸", "门铃", "电表", "光伏", "空气质量", "空调", "умный дом", "датчик", "погода", "термостат", "полив", "аквариум", "счётчик"]),
    ("security", ("Tools & Security", "工具与安全", "الأدوات والأمن", "Инструменты и безопасность"),
     ["badusb", "pentest", "keylogger", "passkey", "security key", "hsm", "flipper",
      "logic analyzer", "oscilloscope", "probe", "debug", "multimeter", "usb", "script",
      "secure boot", "offensive", "lockpick", "sinkhole", "adblock", "dma", "gps",
      "navigat", "schematic", "password", "fido", "hacking", "hacker", "toolkit",
      "scope", "obfuscat", "reverse-engineer", "bench",
      "安全", "渗透", "抓包", "示波器", "逻辑分析仪", "调试器", "破解", "密码", "总线", "烧录", "безопасность", "осциллограф", "отладка", "пароль", "анализатор"]),
    ("input", ("Input Devices", "输入设备", "أجهزة الإدخال", "Устройства ввода"),
     ["keyboard", "macropad", "trackpad", "mouse", "controller", "encoder", "knob",
      "haptic", "remote", "button", "dial",
      "键盘", "鼠标", "旋钮", "编码器", "按键", "遥控器", "触摸", "клавиатура", "мышь", "энкодер", "кнопка", "пульт"]),
    ("wearable", ("Wearables", "可穿戴", "الأجهزة القابلة للارتداء", "Носимые устройства"),
     ["watch", "wearable", "badge", "ring", "glasses", "bracelet", "smartwatch",
      "手表", "手环", "可穿戴", "徽章", "眼镜", "项链", "браслет", "носимый", "бейдж", "очки"]),
    ("vision", ("Vision", "视觉", "الرؤية", "Зрение"),
     ["camera", "vision", "ocr", "ai", "llm", "chatgpt", "voice assistant", "detection",
      "recognition", "tracking",
      "摄像头", "视觉", "识别", "人脸", "图像", "拍照", "摄像", "目标检测", "камера", "зрение", "распознавание", "детектор"]),
    ("misc", ("Other", "其他", "أخرى", "Прочее"), []),
]

LABELS = {k: {"en": v[0], "zh": v[1], "ar": v[2], "ru": v[3]} for k, v, _ in CATEGORIES}


def _rx(words: list[str]) -> re.Pattern:
    parts = []
    for w in words:
        e = re.escape(w)
        # short tokens need word boundaries, otherwise "ai" hits aircon/chain/said
        cjk = any("\u4e00" <= ch <= "\u9fff" or "\u0400" <= ch <= "\u04ff" for ch in w)
        parts.append(e if cjk else (rf"\b{e}\b" if len(w) <= 3 else e))
    return re.compile("|".join(parts), re.I)


_COMPILED = [(k, _rx(words)) for k, _labels, words in CATEGORIES if words]


def classify(item: dict) -> list[str]:
    blob = f"{item.get('title', '')} {item.get('summary', '')}"
    hits = [k for k, rx in _COMPILED if rx.search(blob)]
    return hits[:3] or ["misc"]
