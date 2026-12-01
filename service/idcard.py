from io import BytesIO
import qrcode
from django.core.files.base import ContentFile
from PIL import Image, ImageDraw, ImageFont


def generate_id_card(profile):
    user = profile.user
    if not profile.service_id:
        profile.service_id = f"SP{user.date_joined.year}{profile.pk:03d}"

    service_category = profile.service_category.name if profile.service_category else "-"

    lines = [
        f"Name: {user.get_full_name() or user.username}",
        f"ID: {profile.service_id}",
        f"Service: {service_category}",
        f"Email: {user.email}",
        f"Phone: {profile.phone}",
        f"Joined: {user.date_joined:%d-%m-%Y}",
    ]

    card = Image.new("RGB", (700, 350), "white")
    draw = ImageDraw.Draw(card)
    font = ImageFont.load_default(size=22)
    draw.rectangle([0, 0, 700, 80], fill="navy")
    draw.text((20, 25), "SERVICE PROVIDER ID CARD", fill="white", font=font)
    for i, line in enumerate(lines):
        draw.text((20, 110 + i * 40), line, fill="black", font=font)

    qr = qrcode.make("\n".join(lines)).get_image().resize((200, 200))
    card.paste(qr, (480, 110))

    buffer = BytesIO()
    card.save(buffer, "PNG")
    profile.id_card.save(
        f"{profile.service_id}.png", ContentFile(buffer.getvalue()), save=False
    )
    profile.save(update_fields=["service_id", "id_card"])