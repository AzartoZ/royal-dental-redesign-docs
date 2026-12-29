"""Verified clinic data for Stomatološka ordinacija NovaDent Studio — dr Milan Kovačević (demo).

All entries are strictly sourced from verified public clinic information in
projects/royal-dental-novi-sad/brief.md.
"""

from __future__ import annotations

from copy import deepcopy
from typing import Any

CLINIC_DATA: dict[str, Any] = {
    "name": "Stomatološka ordinacija NovaDent Studio — dr Milan Kovačević (demo)",
    "short_name": "NovaDent Studio",
    "lead_doctor": "dr Milan Kovačević (demo)",
    "city": "Novi Sad",
    "country": "Srbija",
    "address": "Bulevar Primera 12 (demo), 21000 Novi Sad",
    "phone_display": "060/000-0000",
    "phone_e164": "+381 60 000 0000",
    "phone_href": "tel:+381600000000",
    "email": "kontakt@novadent-demo.example",
    "email_href": "mailto:kontakt@novadent-demo.example",
    "whatsapp_url": "https://wa.me/381600000000",
    "viber_url": "viber://chat?number=%2B381600000000",
    "maps_query_url": (
        "https://www.google.com/maps/search/?api=1&query="
        "Novi+Sad,+Serbia"
    ),
    "free_first_exam": (
        "Prvi pregled je besplatan — uključuje konsultacije, "
        "analizu RTG snimaka i izradu plana terapije."
    ),
    "promise": "Intervencije bez bola.",
    "lab_partner": "DemoLab Partner",
    "working_hours": [
        {"days": "Ponedeljak, Sreda, Petak", "hours": "11:00–19:00"},
        {"days": "Utorak, Četvrtak", "hours": "10:00–18:00"},
        {"days": "Subota i Nedelja", "hours": "Ne radimo"},
    ],
    "working_hours_note": "Mogućnost zakazivanja i van radnog vremena na poziv.",
    "principles": [
        {
            "number": "01",
            "title": "Pacijenti kao bliski prijatelji",
            "description": "Naše pacijente tretiramo kao bliske prijatelje.",
        },
        {
            "number": "02",
            "title": "Najnoviji tehnološki trendovi",
            "description": "Praćenje i primena najnovijih tehnoloških trendova u stomatologiji.",
        },
        {
            "number": "03",
            "title": "Najbolji materijali na tržištu",
            "description": "Najbolji materijali na tržištu i uska saradnja sa laboratorijom DemoLab Partner.",
        },
    ],
    "services": [
        {
            "id": "fiksna-protetika",
            "name": "Fiksna protetika",
            "category": "Protetika i tehnika",
            "summary": "Mostovi i keramičke / cirkonijum krunice za prirodan izgled i funkcionalnost.",
        },
        {
            "id": "mobilna-protetika",
            "name": "Mobilna protetika",
            "category": "Protetika i tehnika",
            "summary": "Totalne, parcijalne akrilatne i savitljive vironit / Thermosense proteze.",
        },
        {
            "id": "zubna-tehnika",
            "name": "Zubna tehnika",
            "category": "Protetika i tehnika",
            "summary": "Precizna izrada protetskih radova u uskoj saradnji sa laboratorijom DemoLab Partner.",
        },
        {
            "id": "oralna-hirurgija",
            "name": "Oralna hirurgija",
            "category": "Lečenje i preventiva",
            "summary": "Bezbolni oralnohirurški zahvati uz savremenu anesteziju i posvećen oporavak.",
        },
        {
            "id": "ortodoncija",
            "name": "Ortodoncija",
            "category": "Estetika i ortodoncija",
            "summary": "Mobilni i fiksni ortodontski aparati za decu i odrasle.",
        },
        {
            "id": "parodontologija",
            "name": "Parodontologija",
            "category": "Lečenje i preventiva",
            "summary": "Uklanjanje kamenca, obrada parodontalnih džepova i očuvanje zdravlja desni.",
        },
        {
            "id": "decja-stomatologija",
            "name": "Dečja stomatologija",
            "category": "Lečenje i preventiva",
            "summary": "Strpljiv i nežan pristup najmlađim pacijentima bez straha.",
        },
        {
            "id": "izbeljivanje-zuba",
            "name": "Izbeljivanje zuba",
            "category": "Estetika i ortodoncija",
            "summary": "Lasersko, ordinacijsko i kućno beljenje splintovima.",
        },
        {
            "id": "endodoncija",
            "name": "Endodoncija",
            "category": "Lečenje i preventiva",
            "summary": "Temeljno i bezbolno lečenje zubnih kanala radi očuvanja prirodnog zuba.",
        },
    ],
    "pricing_note": (
        "Cene su izražene u evrima (€); plaćanje se vrši isključivo u dinarskoj protivvrednosti."
    ),
    "pricing": [
        {
            "id": "plombe-i-lecenje",
            "category": "Plombe i lečenje",
            "has_promo": False,
            "items": [
                {"name": "Kompozitni ispun (bela plomba)", "price": "od 30 €", "regular_price": None},
                {"name": "Kompozitni ispun MOD", "price": "35 €", "regular_price": None},
                {"name": "Kompozitna nadogradnja", "price": "38 €", "regular_price": None},
                {"name": "Aplikacija leka", "price": "17 €", "regular_price": None},
            ],
        },
        {
            "id": "higijena-i-dijagnostika",
            "category": "Higijena i dijagnostika",
            "has_promo": False,
            "items": [
                {"name": "Uklanjanje zubnog kamenca i poliranje", "price": "25 €", "regular_price": None},
                {"name": "Peskiranje zuba", "price": "13 €", "regular_price": None},
                {"name": "Obrada parodontalnog džepa", "price": "13 €", "regular_price": None},
                {"name": "RTG snimak jednog zuba", "price": "8 €", "regular_price": None},
            ],
        },
        {
            "id": "beljenje-zuba",
            "category": "Beljenje zuba",
            "has_promo": True,
            "items": [
                {"name": "Lasersko beljenje", "price": "125 €", "regular_price": "240 €"},
                {"name": "Ordinacijsko beljenje", "price": "125 €", "regular_price": "240 €"},
                {"name": "Kućno beljenje splintovima", "price": "125 €", "regular_price": "240 €"},
            ],
        },
        {
            "id": "fasete-i-krunice",
            "category": "Fasete i krunice",
            "has_promo": True,
            "items": [
                {"name": "Kompozitne fasete", "price": "52 €", "regular_price": None},
                {"name": "Metalokeramička kruna", "price": "od 115 €", "regular_price": "125 €"},
                {
                    "name": "Cirkonijum (bezmetalna) keramička kruna",
                    "price": "od 220 €",
                    "regular_price": "240 €",
                },
                {"name": "Livena nadogradnja", "price": "25 €", "regular_price": None},
                {"name": "Fiberglas nadogradnja", "price": "50 €", "regular_price": "60 €"},
            ],
        },
        {
            "id": "proteze",
            "category": "Proteze",
            "has_promo": False,
            "items": [
                {"name": "Totalna proteza", "price": "300 €", "regular_price": None},
                {"name": "Parcijalna akrilatna proteza", "price": "330 €", "regular_price": None},
                {
                    "name": "Beli vironit / Thermosense savitljiva proteza",
                    "price": "425 €",
                    "regular_price": None,
                },
            ],
        },
    ],
    "testimonials": [
        {
            "author": "Anita",
            "city": "Osijek",
            "role": "Menadžer",
            "quote": (
                "Već dvije godine ja i moja obitelj dolazimo u ordinaciju i nije nam problem "
                "da putujemo do Novog Sada da bi sredili zube. Svaka preporuka za dr Kovačevića "
                "jer nam uvijek izađe u susret s terminima, a i sa cijenom. Novi zubi su mi prelijepi."
            ),
        },
        {
            "author": "Jovan",
            "city": "Novi Sad",
            "role": "Programer",
            "quote": (
                "Moja devojka i ja dolazimo već duže vreme i uvek smo zadovoljni kvalitetom i cenom. "
                "Zahvaljujem se doktoru Milanu jer sam uz pomoć njega izgubio strah od zubara. "
                "Sve preporuke, uvek se osećamo kao kod kuće."
            ),
        },
        {
            "author": "Aleksandar",
            "city": "Minhen",
            "role": "Prodavac",
            "quote": (
                "U ordinaciji su mi urađene navlake na 6 zuba. Hvala puno doktoru Milanu jer mi je "
                "izašao u susret sa terminima i brzinom kojom je rad završen. Veliki pozdrav iz Minhena!"
            ),
        },
    ],
}


def get_clinic_data() -> dict[str, Any]:
    """Return a deep copy of verified clinic data."""
    return deepcopy(CLINIC_DATA)
