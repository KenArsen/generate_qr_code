from fastapi import FastAPI, Query
from fastapi.responses import FileResponse
from starlette.background import BackgroundTask
from pydantic import BaseModel
from segno import helpers, make_qr
import tempfile
import os

app = FastAPI(
    title="QR-коды API (Segno, async)",
    description="API для генерации QR-кодов разных типов (URL, Email, WiFi, Geo) "
                "с настройкой стиля через query-параметры: масштаб, рамка, цвета, поворот.",
    version="1.0.0"
)

# ========= MODELS ========= #

class URLReq(BaseModel):
    url: str

class EmailReq(BaseModel):
    email: str
    subject: str | None = None
    body: str | None = None

class WiFiReq(BaseModel):
    ssid: str
    password: str
    security: str = "WPA"
    hidden: bool = False

class GeoReq(BaseModel):
    lat: float
    lon: float


# ========= UTILS ========= #

def save_temp_file(pil_image, suffix=".png"):
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
    tmp.close()
    pil_image.save(tmp.name)
    return tmp.name

def apply_style(qr_obj, scale: int, border: int, light: str, dark: str,
                data_light: str | None, data_dark: str | None,
                angle: float | None, expand: bool):
    """Применяет стили к QR-коду"""
    params = {"scale": scale, "border": border, "light": light, "dark": dark}
    if data_light: params["data_light"] = data_light
    if data_dark: params["data_dark"] = data_dark

    pil = qr_obj.to_pil(**params)
    if angle is not None:
        pil = pil.rotate(angle, expand=expand)
    return pil


# ========= ENDPOINTS ========= #

@app.post("/qr/url", summary="QR-код для URL")
async def qr_url(
    req: URLReq,
    scale: int = Query(5, ge=1, description="Масштаб QR-кода (размер каждого модуля)"),
    border: int = Query(4, ge=0, description="Толщина границы вокруг QR-кода (в модулях)"),
    light: str = Query("white", description="Цвет фона QR-кода"),
    dark: str = Query("black", description="Цвет основного узора QR-кода"),
    data_light: str | None = Query(None, description="Цвет светлых данных (если нужен отдельный цвет)"),
    data_dark: str | None = Query(None, description="Цвет тёмных данных (если нужен отдельный цвет)"),
    angle: float | None = Query(None, description="Поворот QR-кода в градусах"),
    expand: bool = Query(True, description="Увеличивать размер изображения при повороте")
):
    qr = make_qr(req.url)
    pil = apply_style(qr, scale, border, light, dark, data_light, data_dark, angle, expand)
    path = save_temp_file(pil)
    return FileResponse(path, media_type="image/png", filename="url_qr.png",
                        background=BackgroundTask(os.remove, path))


@app.post("/qr/email", summary="QR-код для Email")
async def qr_email(
    req: EmailReq,
    scale: int = Query(5, ge=1, description="Масштаб QR-кода (размер каждого модуля)"),
    border: int = Query(4, ge=0, description="Толщина границы вокруг QR-кода (в модулях)"),
    light: str = Query("white", description="Цвет фона QR-кода"),
    dark: str = Query("black", description="Цвет основного узора QR-кода"),
    data_light: str | None = Query(None, description="Цвет светлых данных (если нужен отдельный цвет)"),
    data_dark: str | None = Query(None, description="Цвет тёмных данных (если нужен отдельный цвет)"),
    angle: float | None = Query(None, description="Поворот QR-кода в градусах"),
    expand: bool = Query(True, description="Увеличивать размер изображения при повороте")
):
    qr = helpers.make_email(req.email, subject=req.subject, body=req.body)
    pil = apply_style(qr, scale, border, light, dark, data_light, data_dark, angle, expand)
    path = save_temp_file(pil)
    return FileResponse(path, media_type="image/png", filename="email_qr.png",
                        background=BackgroundTask(os.remove, path))


@app.post("/qr/wifi", summary="QR-код для WiFi")
async def qr_wifi(
    req: WiFiReq,
    scale: int = Query(5, ge=1, description="Масштаб QR-кода (размер каждого модуля)"),
    border: int = Query(4, ge=0, description="Толщина границы вокруг QR-кода (в модулях)"),
    light: str = Query("white", description="Цвет фона QR-кода"),
    dark: str = Query("black", description="Цвет основного узора QR-кода"),
    data_light: str | None = Query(None, description="Цвет светлых данных (если нужен отдельный цвет)"),
    data_dark: str | None = Query(None, description="Цвет тёмных данных (если нужен отдельный цвет)"),
    angle: float | None = Query(None, description="Поворот QR-кода в градусах"),
    expand: bool = Query(True, description="Увеличивать размер изображения при повороте")
):
    qr = helpers.make_wifi(ssid=req.ssid, password=req.password, security=req.security, hidden=req.hidden)
    pil = apply_style(qr, scale, border, light, dark, data_light, data_dark, angle, expand)
    path = save_temp_file(pil)
    return FileResponse(path, media_type="image/png", filename="wifi_qr.png",
                        background=BackgroundTask(os.remove, path))


@app.post("/qr/geo", summary="QR-код для Geo-координат")
async def qr_geo(
    req: GeoReq,
    scale: int = Query(5, ge=1, description="Масштаб QR-кода (размер каждого модуля)"),
    border: int = Query(4, ge=0, description="Толщина границы вокруг QR-кода (в модулях)"),
    light: str = Query("white", description="Цвет фона QR-кода"),
    dark: str = Query("black", description="Цвет основного узора QR-кода"),
    data_light: str | None = Query(None, description="Цвет светлых данных (если нужен отдельный цвет)"),
    data_dark: str | None = Query(None, description="Цвет тёмных данных (если нужен отдельный цвет)"),
    angle: float | None = Query(None, description="Поворот QR-кода в градусах"),
    expand: bool = Query(True, description="Увеличивать размер изображения при повороте")
):
    qr = helpers.make_geo(lat=req.lat, lng=req.lon)
    pil = apply_style(qr, scale, border, light, dark, data_light, data_dark, angle, expand)
    path = save_temp_file(pil)
    return FileResponse(path, media_type="image/png", filename="geo_qr.png",
                        background=BackgroundTask(os.remove, path))
