import os
from datetime import timedelta

import requests

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from flask_sqlalchemy import SQLAlchemy
from flask_login import (
    LoginManager,
    UserMixin,
    login_user,
    logout_user,
    login_required,
    current_user
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from dotenv import load_dotenv


# =========================================================
# LOAD ENVIRONMENT VARIABLES
# =========================================================

load_dotenv()


# =========================================================
# CREATE FLASK APP
# =========================================================

app = Flask(__name__)

BASE_DIR = os.path.abspath(
    os.path.dirname(__file__)
)

DATABASE_DIR = os.path.join(
    BASE_DIR,
    "database"
)

os.makedirs(
    DATABASE_DIR,
    exist_ok=True
)


# =========================================================
# FLASK CONFIGURATION
# =========================================================

app.config["SECRET_KEY"] = os.getenv(
    "SECRET_KEY",
    "BOOSTIFY_STORE_DEVELOPMENT_SECRET_CHANGE_IN_PRODUCTION"
)

app.config["SQLALCHEMY_DATABASE_URI"] = (
    "sqlite:///"
    + os.path.join(
        DATABASE_DIR,
        "boostify.db"
    )
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(
    days=7
)

app.config["SESSION_COOKIE_HTTPONLY"] = True

app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

app.config["SESSION_COOKIE_SECURE"] = False


# =========================================================
# DATABASE
# =========================================================

db = SQLAlchemy(app)


# =========================================================
# USER MODEL
# =========================================================

class User(UserMixin, db.Model):

    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(120),
        nullable=False
    )

    email = db.Column(
        db.String(180),
        unique=True,
        nullable=False
    )

    phone = db.Column(
        db.String(30),
        nullable=False
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )


# =========================================================
# LOGIN MANAGER
# =========================================================

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "login"

login_manager.login_message = (
    "يرجى تسجيل الدخول أولاً للوصول إلى هذه الصفحة."
)

login_manager.login_message_category = "warning"


# =========================================================
# USER LOADER
# =========================================================

@login_manager.user_loader
def load_user(user_id):

    try:

        return db.session.get(
            User,
            int(user_id)
        )

    except (ValueError, TypeError):

        return None


# =========================================================
# TELEGRAM CONFIGURATION
# =========================================================

BOT_TOKEN = os.getenv(
    "BOT_TOKEN"
)

TELEGRAM_CHAT_ID = os.getenv(
    "TELEGRAM_CHAT_ID"
)


# =========================================================
# SEND MESSAGE TO TELEGRAM
# =========================================================

def send_telegram_message(message):

    if not BOT_TOKEN or not TELEGRAM_CHAT_ID:

        print(
            "Telegram settings are missing in .env"
        )

        return False

    url = (
        f"https://api.telegram.org/bot"
        f"{BOT_TOKEN}/sendMessage"
    )

    data = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message
    }

    try:

        response = requests.post(
            url,
            data=data,
            timeout=10
        )

        if response.ok:

            return True

        print(
            "Telegram Error:",
            response.text
        )

        return False

    except Exception as e:

        print(
            "Telegram Connection Error:",
            e
        )

        return False


# =========================================================
# SERVICES DATA
# =========================================================

SERVICES_DATA = {

    # =====================================================
    # LOGO DESIGN
    # =====================================================

    "logo-design": {

        "title": "تصميم اللوجوهات",

        "english": "Logo Design",

        "description":
            "تصميم لوجو احترافي ومميز يعبر عن هوية علامتك التجارية.",

        "packages": [

            {
                "name": "Basic Logo",
                "description": "تصميم لوجو أساسي واحترافي.",
                "price": 500
            },

            {
                "name": "Standard Logo",
                "description": "تصميم لوجو احترافي مع تفاصيل أكثر.",
                "price": 1000
            },

            {
                "name": "Premium Logo",
                "description": "تصميم لوجو Premium مخصص للبراند.",
                "price": 1500
            },

            {
                "name": "Professional Logo",
                "description": "تصميم لوجو احترافي بمستوى متقدم.",
                "price": 2500
            }

        ]
    },


    # =====================================================
    # BRAND IDENTITY
    # =====================================================

    "brand-identity": {

        "title": "الهوية البصرية",

        "english": "Brand Identity",

        "description":
            "هوية بصرية متكاملة لعلامتك التجارية من اللوجو وحتى عناصر البراند.",

        "packages": [

            {
                "name": "Basic Brand Identity",
                "description": "هوية بصرية أساسية.",
                "price": 2500
            },

            {
                "name": "Standard Brand Identity",
                "description": "هوية بصرية متكاملة بمستوى احترافي.",
                "price": 4500
            },

            {
                "name": "Premium Brand Identity",
                "description": "هوية بصرية Premium للعلامات التجارية.",
                "price": 7000
            },

            {
                "name": "Complete Brand Identity",
                "description": "هوية بصرية كاملة ومتكاملة.",
                "price": 10000
            }

        ]
    },


    # =====================================================
    # SOCIAL MEDIA DESIGNS
    # =====================================================

    "social-media-designs": {

        "title": "تصميمات السوشيال ميديا",

        "english": "Social Media Designs",

        "description":
            "تصميم Posts وباقات شهرية احترافية تناسب نشاطك التجاري.",

        "packages": [

            {
                "name": "Basic — 5 Designs",
                "description": "5 تصميمات للسوشيال ميديا.",
                "price": 799
            },

            {
                "name": "Standard — 10 Designs",
                "description": "10 تصميمات احترافية.",
                "price": 1400
            },

            {
                "name": "Premium — 20 Designs",
                "description": "20 تصميم احترافي.",
                "price": 2500
            },

            {
                "name": "Monthly Package — 30 Designs",
                "description": "30 تصميم خلال الشهر.",
                "price": 3500
            }

        ]
    },


    # =====================================================
    # BUSINESS CARDS
    # =====================================================

    "business-cards": {

        "title": "كروت البيزنس",

        "english": "Business Cards",

        "description":
            "تصميم كروت شخصية وتجارية بشكل احترافي ومميز.",

        "packages": [

            {
                "name": "Basic",
                "description": "تصميم Business Card أساسي.",
                "price": 399
            },

            {
                "name": "Standard",
                "description": "تصميم Business Card احترافي.",
                "price": 499
            },

            {
                "name": "Premium",
                "description": "تصميم Premium مخصص.",
                "price": 799
            }

        ]
    },


    # =====================================================
    # FLYERS
    # =====================================================

    "flyers": {

        "title": "Flyers",

        "english": "Flyer Design",

        "description":
            "تصميم Flyers إعلانية احترافية للحملات والأنشطة التجارية.",

        "packages": [

            {
                "name": "Basic",
                "description": "Flyer أساسي.",
                "price": 599
            },

            {
                "name": "Standard",
                "description": "Flyer احترافي.",
                "price": 699
            },

            {
                "name": "Premium",
                "description": "Flyer Premium.",
                "price": 999
            }

        ]
    },


    # =====================================================
    # POSTERS
    # =====================================================

    "posters": {

        "title": "البوسترات",

        "english": "Posters",

        "description":
            "تصميم Posters للحملات والإعلانات والعروض.",

        "packages": [

            {
                "name": "Basic",
                "description": "Poster أساسي.",
                "price": 400
            },

            {
                "name": "Standard",
                "description": "Poster احترافي.",
                "price": 750
            },

            {
                "name": "Premium",
                "description": "Poster Premium.",
                "price": 1000
            }

        ]
    },


    # =====================================================
    # BANNERS
    # =====================================================

    "banners": {

        "title": "البانرات",

        "english": "Banners",

        "description":
            "تصميم Banners للمواقع والإعلانات والسوشيال ميديا.",

        "packages": [

            {
                "name": "Basic",
                "description": "Banner أساسي.",
                "price": 600
            },

            {
                "name": "Standard",
                "description": "Banner احترافي.",
                "price": 750
            },

            {
                "name": "Premium",
                "description": "Banner Premium.",
                "price": 900
            }

        ]
    },


    # =====================================================
    # PACKAGING
    # =====================================================

    "packaging": {

        "title": "تصميم التغليف",

        "english": "Packaging Design",

        "description":
            "تصميم عبوات وتغليف احترافي للمنتجات والعلامات التجارية.",

        "packages": [

            {
                "name": "Basic",
                "description": "تصميم تغليف أساسي.",
                "price": 1000
            },

            {
                "name": "Standard",
                "description": "تصميم تغليف احترافي.",
                "price": 2000
            },

            {
                "name": "Premium",
                "description": "تصميم تغليف Premium.",
                "price": 3500
            },

            {
                "name": "Complete Packaging",
                "description": "حل تغليف كامل ومتكامل.",
                "price": 7450
            }

        ]
    },


    # =====================================================
    # MENU DESIGN
    # =====================================================

    "menu-design": {

        "title": "تصميم المنيو",

        "english": "Menu Design",

        "description":
            "تصميم Menus احترافية للمطاعم والكافيهات.",

        "packages": [

            {
                "name": "Basic",
                "description": "منيو أساسية.",
                "price": 500
            },

            {
                "name": "Standard",
                "description": "منيو احترافية.",
                "price": 900
            },

            {
                "name": "Premium",
                "description": "منيو Premium.",
                "price": 1500
            },

            {
                "name": "Complete Menu",
                "description": "منيو كاملة ومتكاملة.",
                "price": 2499
            }

        ]
    },


    # =====================================================
    # PRESENTATION
    # =====================================================

    "presentation": {

        "title": "العروض التقديمية",

        "english": "Presentation Design",

        "description":
            "تصميم عروض تقديمية احترافية للشركات والأعمال.",

        "packages": [

            {
                "name": "Basic",
                "description": "عرض تقديمي أساسي.",
                "price": 500
            },

            {
                "name": "Standard",
                "description": "عرض تقديمي احترافي.",
                "price": 1000
            },

            {
                "name": "Premium",
                "description": "عرض تقديمي Premium.",
                "price": 1800
            },

            {
                "name": "Professional",
                "description": "عرض تقديمي احترافي متقدم.",
                "price": 3000
            }

        ]
    },


    # =====================================================
    # BROCHURE
    # =====================================================

    "brochure": {

        "title": "البروشورات",

        "english": "Brochure Design",

        "description":
            "تصميم Brochure احترافي لعرض خدماتك ومنتجاتك.",

        "packages": [

            {
                "name": "Basic",
                "description": "Brochure أساسي.",
                "price": 600
            },

            {
                "name": "Standard",
                "description": "Brochure احترافي.",
                "price": 1000
            },

            {
                "name": "Premium",
                "description": "Brochure Premium.",
                "price": 1500
            },

            {
                "name": "Professional",
                "description": "Brochure احترافي متقدم.",
                "price": 2500
            }

        ]
    },


    # =====================================================
    # WEBSITE DESIGN
    # =====================================================

    "website-design": {

        "title": "تصميم المواقع",

        "english": "Website Design",

        "description":
            "تصميم مواقع احترافية ومتجاوبة لجميع أنواع الأنشطة.",

        "packages": [

            {
                "name": "Starter Website",
                "description":
                    "موقع حتى 5 صفحات + Responsive + WhatsApp + Forms + Basic SEO.",
                "price": 5450
            },

            {
                "name": "Business Website",
                "description":
                    "حتى 8 صفحات + UI/UX + Animations + Portfolio + Forms + Analytics.",
                "price": 7999
            },

            {
                "name": "Professional Website",
                "description":
                    "حتى 12 صفحة + UI/UX متقدم + React/Backend + Database عند الحاجة.",
                "price": 13999
            },

            {
                "name": "Premium Website",
                "description":
                    "High-End + 3D + Dashboard + Database + APIs + SEO + Analytics.",
                "price": 23999
            }

        ]
    },


    # =====================================================
    # LANDING PAGE
    # =====================================================

    "landing-page": {

        "title": "صفحات الهبوط",

        "english": "Landing Page Design",

        "description":
            "صفحات هبوط مخصصة للتحويلات والإعلانات والـ Leads.",

        "packages": [

            {
                "name": "Starter",
                "description":
                    "Landing Page بسيطة + Responsive + CTA + WhatsApp + Contact Form.",
                "price": 1299
            },

            {
                "name": "Business",
                "description":
                    "صفحة متعددة الأقسام + UI/UX + Animations + Forms + Basic SEO.",
                "price": 3299
            },

            {
                "name": "Premium",
                "description":
                    "تصميم مخصص + Animations + Glow/Glassmorphism + Analytics + Performance.",
                "price": 5999
            },

            {
                "name": "Conversion Pro",
                "description":
                    "Conversion-focused + CTA Strategy + Tracking + Meta Pixel + Lead Form.",
                "price": 7700
            }

        ]
    },


    # =====================================================
    # CONTENT CREATION
    # =====================================================

    "content-creation": {

        "title": "صناعة المحتوى",

        "english": "Content Creation",

        "description":
            "Posts، Captions، Content Calendar، Scripts وأفكار Reels.",

        "packages": [

            {
                "name": "5 Posts",
                "description": "كتابة 5 Posts.",
                "price": 399
            },

            {
                "name": "10 Posts",
                "description": "كتابة 10 Posts.",
                "price": 549
            },

            {
                "name": "20 Posts",
                "description": "كتابة 20 Posts.",
                "price": 999
            },

            {
                "name": "30 Posts",
                "description": "كتابة 30 Posts.",
                "price": 1399
            },

            {
                "name": "10 Captions",
                "description": "10 Captions.",
                "price": 579
            },

            {
                "name": "20 Captions",
                "description": "20 Captions.",
                "price": 449
            },

            {
                "name": "30 Captions",
                "description": "30 Captions.",
                "price": 649
            },

            {
                "name": "Content Calendar — أسبوع",
                "description": "خطة محتوى لمدة أسبوع.",
                "price": 399
            },

            {
                "name": "Content Calendar — شهر",
                "description": "خطة محتوى لمدة شهر.",
                "price": 999
            },

            {
                "name": "Content Calendar — 3 شهور",
                "description": "خطة محتوى لمدة 3 شهور.",
                "price": 2499
            },

            {
                "name": "5 Scripts",
                "description": "كتابة 5 Scripts.",
                "price": 349
            },

            {
                "name": "10 Scripts",
                "description": "كتابة 10 Scripts.",
                "price": 649
            },

            {
                "name": "20 Scripts",
                "description": "كتابة 20 Scripts.",
                "price": 1199
            },

            {
                "name": "10 Reels Ideas",
                "description": "10 أفكار Reels.",
                "price": 299
            },

            {
                "name": "20 Reels Ideas",
                "description": "20 فكرة Reels.",
                "price": 499
            },

            {
                "name": "30 Reels Ideas",
                "description": "30 فكرة Reels.",
                "price": 699
            },

            {
                "name": "50 Reels Ideas",
                "description": "50 فكرة Reels.",
                "price": 999
            }

        ]
    },


    # =====================================================
    # PAID ADS
    # =====================================================

    "paid-ads": {

        "title": "الإعلانات الممولة",

        "english": "Paid Advertising",

        "description":
            "إعداد الجمهور والحملة والـCreative والمتابعة وتحسين النتائج والتقارير.",

        "packages": [

            {
                "name": "Campaign Management",

                "description":
                    "إدارة الحملات الإعلانية، إعداد الجمهور والاستهداف، إعداد الحملة، كتابة الإعلان، تصميم الـCreative، المتابعة والتقارير.",

                "price": None
            }

        ]
    },


    # =====================================================
    # SOCIAL MEDIA SERVICES
    # =====================================================

    "social-media": {

        "title": "خدمات السوشيال ميديا",

        "english": "Social Media Services",

        "description":
            "زيادة المتابعين والمشاهدات واللايكات والتفاعل لمختلف منصات التواصل الاجتماعي.",

        "packages": [

            # Instagram Followers

            {
                "name": "Instagram Followers — 1,000 مصري",
                "description": "زيادة 1,000 متابع Instagram مصري.",
                "price": 390
            },

            {
                "name": "Instagram Followers — 2,000 مصري",
                "description": "زيادة 2,000 متابع Instagram مصري.",
                "price": 690
            },

            {
                "name": "Instagram Followers — 5,000 مصري",
                "description": "زيادة 5,000 متابع Instagram مصري.",
                "price": 1700
            },

            {
                "name": "Instagram Followers — 10,000 مصري",
                "description": "زيادة 10,000 متابع Instagram مصري.",
                "price": 3650
            },


            # Facebook Followers

            {
                "name": "Facebook Followers — 2,000 أجانب",
                "description": "زيادة 2,000 متابع Facebook أجانب.",
                "price": 95
            },

            {
                "name": "Facebook Followers — 5,000 أجانب",
                "description": "زيادة 5,000 متابع Facebook أجانب.",
                "price": 179
            },

            {
                "name": "Facebook Followers — 10,000 أجانب",
                "description": "زيادة 10,000 متابع Facebook أجانب.",
                "price": 270
            },

            {
                "name": "Facebook Followers — 20,000 أجانب",
                "description": "زيادة 20,000 متابع Facebook أجانب.",
                "price": 480
            },

            {
                "name": "Facebook Followers — 50,000 أجانب",
                "description": "زيادة 50,000 متابع Facebook أجانب.",
                "price": 980
            },

            {
                "name": "Facebook Followers — 100,000 أجانب",
                "description": "زيادة 100,000 متابع Facebook أجانب.",
                "price": 3500
            },


            # Instagram Likes

            {
                "name": "Instagram Likes — 1,000 أجانب",
                "description": "1,000 Instagram Likes أجانب.",
                "price": 21
            },

            {
                "name": "Instagram Likes — 1,500 أجانب",
                "description": "1,500 Instagram Likes أجانب.",
                "price": 35
            },

            {
                "name": "Instagram Likes — 2,000 أجانب",
                "description": "2,000 Instagram Likes أجانب.",
                "price": 50
            },

            {
                "name": "Instagram Likes — 2,500 أجانب",
                "description": "2,500 Instagram Likes أجانب.",
                "price": 65
            },

            {
                "name": "Instagram Likes — 5,000 أجانب",
                "description": "5,000 Instagram Likes أجانب.",
                "price": 150
            },

            {
                "name": "Instagram Likes — 10,000 أجانب",
                "description": "10,000 Instagram Likes أجانب.",
                "price": 350
            },

            {
                "name": "Instagram Likes — 25,000 أجانب",
                "description": "25,000 Instagram Likes أجانب.",
                "price": 950
            },

            {
                "name": "Instagram Likes — 50,000 أجانب",
                "description": "50,000 Instagram Likes أجانب.",
                "price": 1950
            },

            {
                "name": "Instagram Likes — 100,000 أجانب",
                "description": "100,000 Instagram Likes أجانب.",
                "price": 3950
            },


            # Instagram Views

            {
                "name": "Instagram Views — 100",
                "description": "100 مشاهدة Instagram بدون ضمان.",
                "price": 10
            },

            {
                "name": "Instagram Views — 200",
                "description": "200 مشاهدة Instagram بدون ضمان.",
                "price": 15
            },

            {
                "name": "Instagram Views — 500",
                "description": "500 مشاهدة Instagram بدون ضمان.",
                "price": 30
            },

            {
                "name": "Instagram Views — 1,000",
                "description": "1,000 مشاهدة Instagram بدون ضمان.",
                "price": 45
            },

            {
                "name": "Instagram Views — 5,000",
                "description": "5,000 مشاهدة Instagram بدون ضمان.",
                "price": 150
            },

            {
                "name": "Instagram Views — 10,000",
                "description": "10,000 مشاهدة Instagram بدون ضمان.",
                "price": 275
            },

            {
                "name": "Instagram Views — 25,000",
                "description": "25,000 مشاهدة Instagram بدون ضمان.",
                "price": 550
            },

            {
                "name": "Instagram Views — 50,000",
                "description": "50,000 مشاهدة Instagram بدون ضمان.",
                "price": 950
            },

            {
                "name": "Instagram Views — 100,000",
                "description": "100,000 مشاهدة Instagram بدون ضمان.",
                "price": 1650
            },

            {
                "name": "Instagram Views — 250,000",
                "description": "250,000 مشاهدة Instagram بدون ضمان.",
                "price": 3500
            },

            {
                "name": "Instagram Views — 500,000",
                "description": "500,000 مشاهدة Instagram بدون ضمان.",
                "price": 6000
            },

            {
                "name": "Instagram Views — 1,000,000",
                "description": "1,000,000 مشاهدة Instagram بدون ضمان.",
                "price": 10500
            }

        ]
    }

}


# =========================================================
# MAIN ROUTE
# =========================================================

@app.route("/")
def index():

    return render_template(
        "index.html"
    )


# =========================================================
# SERVICES PAGE
# =========================================================

@app.route("/services")
@login_required
def services():

    return render_template(
        "services.html"
    )


# =========================================================
# DIGITAL SUBSCRIPTIONS
# =========================================================

@app.route("/subscriptions")
@login_required
def subscriptions():

    return render_template(
        "subscriptions.html"
    )


# =========================================================
# INDIVIDUAL SERVICE PAGE
# =========================================================

@app.route("/service/<service_name>")
@login_required
def service(service_name):

    service_data = SERVICES_DATA.get(
        service_name
    )

    if not service_data:

        return render_template(
            "service.html",
            service_name=service_name,
            service_data=None
        )

    return render_template(
        "service.html",
        service_name=service_name,
        service_data=service_data
    )


# =========================================================
# CONTACT
# =========================================================

@app.route("/contact")
@login_required
def contact():

    return render_template(
        "contact.html"
    )


# =========================================================
# LOGIN
# =========================================================

@app.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if current_user.is_authenticated:

        return redirect(
            url_for("services")
        )


    if request.method == "POST":

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )


        if not email or not password:

            flash(
                "من فضلك اكتب البريد الإلكتروني وكلمة المرور.",
                "error"
            )

            return redirect(
                url_for("login")
            )


        user = User.query.filter_by(
            email=email
        ).first()


        if user and check_password_hash(
            user.password,
            password
        ):

            login_user(
                user,
                remember=True
            )

            next_page = request.args.get(
                "next"
            )


            # منع redirect غير آمن
            if not next_page or not next_page.startswith("/"):

                next_page = url_for(
                    "services"
                )


            return redirect(
                next_page
            )


        flash(
            "البريد الإلكتروني أو كلمة المرور غير صحيحة.",
            "error"
        )

        return redirect(
            url_for("login")
        )


    return render_template(
        "login.html"
    )


# =========================================================
# REGISTER
# =========================================================

@app.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if current_user.is_authenticated:

        return redirect(
            url_for("services")
        )


    if request.method == "POST":

        name = request.form.get(
            "name",
            ""
        ).strip()

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        phone = request.form.get(
            "phone",
            ""
        ).strip()

        password = request.form.get(
            "password",
            ""
        )

        confirm_password = request.form.get(
            "confirm_password",
            ""
        )


        # =================================================
        # VALIDATION
        # =================================================

        if not name or not email or not phone or not password:

            flash(
                "من فضلك أكمل جميع البيانات.",
                "error"
            )

            return redirect(
                url_for("register")
            )


        if len(password) < 6:

            flash(
                "كلمة المرور يجب أن تكون 6 أحرف على الأقل.",
                "error"
            )

            return redirect(
                url_for("register")
            )


        if password != confirm_password:

            flash(
                "كلمتا المرور غير متطابقتين.",
                "error"
            )

            return redirect(
                url_for("register")
            )


        existing_user = User.query.filter_by(
            email=email
        ).first()


        if existing_user:

            flash(
                "هذا البريد الإلكتروني مسجل بالفعل.",
                "error"
            )

            return redirect(
                url_for("login")
            )


        # =================================================
        # CREATE USER
        # =================================================

        hashed_password = generate_password_hash(
            password
        )


        user = User(

            name=name,

            email=email,

            phone=phone,

            password=hashed_password

        )


        db.session.add(
            user
        )

        db.session.commit()


        # =================================================
        # LOGIN AFTER REGISTER
        # =================================================

        login_user(
            user,
            remember=True
        )


        next_page = request.args.get(
            "next"
        )


        if not next_page or not next_page.startswith("/"):

            next_page = url_for(
                "services"
            )


        return redirect(
            next_page
        )


    return render_template(
        "register.html"
    )


# =========================================================
# LOGOUT
# =========================================================

@app.route("/logout")
@login_required
def logout():

    logout_user()

    flash(
        "تم تسجيل الخروج بنجاح.",
        "success"
    )

    return redirect(
        url_for("index")
    )


# =========================================================
# CHECKOUT
# =========================================================

@app.route("/checkout")
@login_required
def checkout():

    product = request.args.get(
        "product",
        "الخدمة المطلوبة"
    ).strip()

    price = request.args.get(
        "price",
        "0"
    ).strip()


    return render_template(
        "checkout.html",
        product=product,
        price=price
    )


# =========================================================
# SEND ORDER
# =========================================================

@app.route(
    "/send-order",
    methods=["POST"]
)
@login_required
def send_order():

    # =====================================================
    # CUSTOMER DATA
    # =====================================================

    name = request.form.get(
        "name",
        current_user.name
    ).strip()

    phone = request.form.get(
        "phone",
        current_user.phone
    ).strip()

    email = request.form.get(
        "email",
        current_user.email
    ).strip()


    notes = request.form.get(
        "notes",
        "لا توجد ملاحظات"
    ).strip()


    # =====================================================
    # ORDER DATA
    # =====================================================

    product = request.form.get(
        "product",
        "الخدمة المطلوبة"
    ).strip()

    price = request.form.get(
        "price",
        "غير محدد"
    ).strip()

    payment_method = request.form.get(
        "payment_method",
        "لم يتم الاختيار"
    ).strip()


    # =====================================================
    # TELEGRAM MESSAGE
    # =====================================================

    telegram_message = f"""
🛒 BOOSTIFY STORE - طلب جديد

━━━━━━━━━━━━━━━━━━

👤 بيانات العميل

الاسم:
{name}

رقم الهاتف:
{phone}

البريد الإلكتروني:
{email}

━━━━━━━━━━━━━━━━━━

📦 تفاصيل الطلب

الخدمة / الاشتراك:
{product}

السعر:
{price} جنيه

طريقة الدفع:
{payment_method}

━━━━━━━━━━━━━━━━━━

📝 التفاصيل:

{notes}

━━━━━━━━━━━━━━━━━━

يرجى مراجعة التحويل والتواصل مع العميل.
"""


    # =====================================================
    # SEND TO TELEGRAM
    # =====================================================

    telegram_sent = send_telegram_message(
        telegram_message
    )


    # =====================================================
    # SUCCESS PAGE
    # =====================================================

    return render_template(
        "order-success.html",
        name=name,
        phone=phone,
        email=email,
        product=product,
        price=price,
        payment_method=payment_method,
        notes=notes,
        telegram_sent=telegram_sent
    )


# =========================================================
# ORDERS
# =========================================================

@app.route("/orders")
@login_required
def orders():

    return render_template(
        "orders.html"
    )


# =========================================================
# 404
# =========================================================

@app.errorhandler(404)
def page_not_found(error):

    return """
    <!DOCTYPE html>
    <html lang="ar" dir="rtl">

    <head>

        <meta charset="UTF-8">

        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">

        <title>404 | BOOSTIFY STORE</title>

    </head>

    <body style="
        margin: 0;
        background: #050505;
        color: white;
        font-family: Arial, sans-serif;
        display: flex;
        align-items: center;
        justify-content: center;
        min-height: 100vh;
        text-align: center;
    ">

        <div>

            <h1 style="
                font-size: 80px;
                margin: 0;
                color: #ff0000;
            ">
                404
            </h1>

            <h2>
                الصفحة غير موجودة
            </h2>

            <p style="color: #999;">
                عذراً، الصفحة التي تبحث عنها غير موجودة.
            </p>

            <a href="/" style="
                display: inline-block;
                margin-top: 20px;
                padding: 12px 25px;
                background: #ff0000;
                color: white;
                text-decoration: none;
                border-radius: 8px;
            ">
                العودة للرئيسية
            </a>

        </div>

    </body>

    </html>
    """, 404


# =========================================================
# 500
# =========================================================

@app.errorhandler(500)
def internal_server_error(error):

    return """
    <!DOCTYPE html>
    <html lang="ar" dir="rtl">

    <head>

        <meta charset="UTF-8">

        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">

        <title>500 | BOOSTIFY STORE</title>

    </head>

    <body style="
        margin: 0;
        background: #050505;
        color: white;
        font-family: Arial, sans-serif;
        display: flex;
        align-items: center;
        justify-content: center;
        min-height: 100vh;
        text-align: center;
    ">

        <div>

            <h1 style="
                font-size: 80px;
                margin: 0;
                color: #ff0000;
            ">
                500
            </h1>

            <h2>
                حدث خطأ في الخادم
            </h2>

            <p style="color: #999;">
                حصل خطأ غير متوقع. حاول مرة أخرى لاحقاً.
            </p>

            <a href="/" style="
                display: inline-block;
                margin-top: 20px;
                padding: 12px 25px;
                background: #ff0000;
                color: white;
                text-decoration: none;
                border-radius: 8px;
            ">
                العودة للرئيسية
            </a>

        </div>

    </body>

    </html>
    """, 500


# =========================================================
# DATABASE INITIALIZATION
# =========================================================

with app.app_context():

    db.create_all()


# =========================================================
# RUN APPLICATION
# =========================================================

if __name__ == "__main__":

    print("")

    print("=" * 55)

    print(
        "              BOOSTIFY STORE"
    )

    print("=" * 55)

    print(
        "Server: http://127.0.0.1:5000"
    )

    print(
        "Environment: Development"
    )

    print("=" * 55)

    print("")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )