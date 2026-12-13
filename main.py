from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from typing import Optional

app = FastAPI(title="تحسین پراپرٹی - Tehseen Property")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Sample initial properties for Islamabad & Rawalpindi
PROPERTIES = [
    {
        "id": 1,
        "title": "10 مرلہ شاندار نیا گھر برائے فروخت",
        "purpose": "خریدیں",
        "type": "گھر",
        "city": "اسلام آباد",
        "sector": "G-9 Markaz",
        "price": "4 کروڑ 80 لاکھ",
        "size": "10 مرلہ",
        "beds": 5,
        "baths": 6,
        "dealer": "تحسین پراپرٹی ڈیلرز",
        "phone": "0300-1234567",
        "image": "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=800&q=80",
        "featured": True
    },
    {
        "id": 2,
        "title": "1 کنال کمرشل / رہائشی پلاٹ",
        "purpose": "خریدیں",
        "type": "پلاٹ",
        "city": "اسلام آباد",
        "sector": "F-10",
        "price": "11 کروڑ 50 لاکھ",
        "size": "1 کنال",
        "beds": 0,
        "baths": 0,
        "dealer": "تحسین پراپرٹی ڈیلرز",
        "phone": "0300-1234567",
        "image": "https://images.unsplash.com/photo-1500382017468-9049fed747ef?auto=format&fit=crop&w=800&q=80",
        "featured": True
    },
    {
        "id": 3,
        "title": "5 مرلہ جدید پورشن برائے کرایہ",
        "purpose": "کرایہ",
        "type": "گھر",
        "city": "راولپنڈی",
        "sector": "بحریہ ٹاؤن فیز 7",
        "price": "65 ہزار / ماہ",
        "size": "5 مرلہ",
        "beds": 3,
        "baths": 3,
        "dealer": "تحسین پراپرٹی ڈیلرز",
        "phone": "0300-1234567",
        "image": "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?auto=format&fit=crop&w=800&q=80",
        "featured": False
    },
    {
        "id": 4,
        "title": "کمرشل دکان مین بلیوارڈ",
        "purpose": "کرایہ",
        "type": "کمرشل",
        "city": "اسلام آباد",
        "sector": "G-9 Markaz",
        "price": "1 لاکھ 20 ہزار / ماہ",
        "size": "400 مربع فٹ",
        "beds": 0,
        "baths": 1,
        "dealer": "تحسین پراپرٹی ڈیلرز",
        "phone": "0300-1234567",
        "image": "https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&w=800&q=80",
        "featured": True
    },
    {
        "id": 5,
        "title": "7 مرلہ ڈبل سٹوری گھر",
        "purpose": "خریدیں",
        "type": "گھر",
        "city": "راولپنڈی",
        "sector": "سیٹلائٹ ٹاؤن",
        "price": "2 کروڑ 90 لاکھ",
        "size": "7 مرلہ",
        "beds": 4,
        "baths": 4,
        "dealer": "تحسین پراپرٹی ڈیلرز",
        "phone": "0300-1234567",
        "image": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=800&q=80",
        "featured": False
    },
    {
        "id": 6,
        "title": "10 مرلہ رہائشی پلاٹ",
        "purpose": "خریدیں",
        "type": "پلاٹ",
        "city": "اسلام آباد",
        "sector": "DHA فیز 2",
        "price": "3 کروڑ 40 لاکھ",
        "size": "10 مرلہ",
        "beds": 0,
        "baths": 0,
        "dealer": "تحسین پراپرٹی ڈیلرز",
        "phone": "0300-1234567",
        "image": "https://images.unsplash.com/photo-1513584684374-8bab748fbf90?auto=format&fit=crop&w=800&q=80",
        "featured": False
    }
]


@app.get("/", response_class=HTMLResponse)
async def home(
    request: Request,
    city: Optional[str] = "",
    purpose: Optional[str] = "",
    prop_type: Optional[str] = "",
    search: Optional[str] = ""
):
    filtered = PROPERTIES
    if city:
        filtered = [p for p in filtered if p["city"] == city]
    if purpose:
        filtered = [p for p in filtered if p["purpose"] == purpose]
    if prop_type:
        filtered = [p for p in filtered if p["type"] == prop_type]
    if search:
        q = search.strip().lower()
        filtered = [
            p for p in filtered
            if q in p["title"].lower() or q in p["sector"].lower() or q in p["city"].lower()
        ]

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "properties": filtered,
            "selected_city": city,
            "selected_purpose": purpose,
            "selected_type": prop_type,
            "search_query": search
        }
    )


@app.post("/add-property")
async def add_property(
    title: str = Form(...),
    purpose: str = Form(...),
    prop_type: str = Form(...),
    city: str = Form(...),
    sector: str = Form(...),
    price: str = Form(...),
    size: str = Form(...),
    dealer: str = Form("تحسین پراپرٹی ڈیلرز"),
    phone: str = Form("0300-1234567")
):
    new_id = max([p["id"] for p in PROPERTIES], default=0) + 1
    new_prop = {
        "id": new_id,
        "title": title,
        "purpose": purpose,
        "type": prop_type,
        "city": city,
        "sector": sector,
        "price": price,
        "size": size,
        "beds": 3 if prop_type == "گھر" else 0,
        "baths": 3 if prop_type == "گھر" else 0,
        "dealer": dealer,
        "phone": phone,
        "image": "https://images.unsplash.com/photo-1564013799919-ab600027ffc6?auto=format&fit=crop&w=800&q=80",
        "featured": True
    }
    PROPERTIES.insert(0, new_prop)
    return JSONResponse({"status": "ok", "property": new_prop})


@app.get("/health")
async def health():
    return {"status": "healthy", "app": "Tehseen Property"}
