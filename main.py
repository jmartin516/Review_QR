import qrcode

url_destination = "https://www.google.com/search?q=seattle+stone+reviews&sca_esv=797028f866d44b27&biw=1440&bih=788&sxsrf=AE3TifMFIugfcQQSa7eLPFM7Ib1BAVpuWA%3A1765057679513&ei=j6Q0adyPH-uc0PEPpoDhYA&oq=seattle+stone+re&gs_lp=Egxnd3Mtd2l6LXNlcnAiEHNlYXR0bGUgc3RvbmUgcmUqAggAMgYQABgWGB4yBhAAGBYYHjIGEAAYFhgeMgYQABgWGB4yBhAAGBYYHjIGEAAYFhgeMgYQABgWGB4yBhAAGBYYHjIIEAAYgAQYogQyBRAAGO8FSMYeUKoFWPcGcAF4AZABAJgBZKABiAKqAQMyLjG4AQHIAQD4AQGYAgSgApQCwgINECMY8AUYsAMYJxieBsICBxAjGLADGCfCAg0QIxjwBRiwAxgnGMkCwgIKEAAYsAMY1gQYR8ICBBAjGCfCAggQABiABBjLAcICCBAAGBYYChgemAMAiAYBkAYKkgcDMy4xoAevFLIHAzIuMbgHjwLCBwUwLjMuMcgHCYAIAA&sclient=gws-wiz-serp&lqi=ChVzZWF0dGxlIHN0b25lIHJldmlld3MiAjgBSL74zvHZuoCACFodEAEYABgBIg1zZWF0dGxlIHN0b25lKgIIAjICZW6SARBjb3VudGVydG9wX3N0b3JlmgFEQ2k5RFFVbFJRVU52WkVOb2RIbGpSamx2VDIxS01sTklSa2RQUjNoTVZFVjBlV0ZZWkRGamJWWk5UMGN4U1ZkdVl4QULgAQD6AQQIABAu&hl=en#lkt=LocalPoiReviews&rlimm=17855238560451239118"

# Configuración del QR
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

# Añadir la URL
qr.add_data(url_destination)
qr.make(fit=True)

# Crear la imagen
img = qr.make_image(fill_color="black", back_color="white")

# Guardar la imagen
file_name = "review_qr.png"
img.save(file_name)

print(f"Código QR generado exitosamente: {file_name}")

