import json
import os
from flask import Blueprint, render_template

from services.market_service import (
    generate_dashboard_data
)

from services.satellite_service import (
    get_latest_satellite_meta,
    get_maritime_intel
)

from config import config


dashboard_bp = Blueprint(
    "dashboard",
    __name__
)


@dashboard_bp.route("/")
def dashboard():

    sat_meta = get_latest_satellite_meta(
        30.0444,
        31.2357
    )

    maritime = get_maritime_intel()

    sectors = generate_dashboard_data()

    # 🌟 ADDED: Establish dynamic UI variables with defaults matching your original mockup
    live_topic = "geopolitics"
    live_threat = "NONE"
    live_score = 6

    # 🌟 ADDED: Intercept live updates pushed out by your background main.py stream
    if os.path.exists("live_intel.json"):
        try:
            with open("live_intel.json", "r", encoding="utf-8") as f:
                pipeline_data = json.load(f)
                live_topic = pipeline_data.get("active_topic", live_topic)
                live_threat = pipeline_data.get("threat_level", live_threat).upper()
                live_score = pipeline_data.get("intel_score", live_score)
        except Exception as e:
            print(f"⚠️ Warning: Could not parse shared pipeline file: {e}")

    return render_template(
        "dashboard.html",

        project_title=config["project_title_en"],
        project_title_ar=config["project_title_ar"],

        profile_pic="/static/images/profile.png",

        signature_name=config["signature_name"],
        signature_project=config["signature_project_ar"],

        # 🌟 ADDED: Pass pipeline data to the templates dynamically
        active_topic=live_topic,
        threat_level=live_threat,
        intel_score=live_score,

        sat_signal=sat_meta["signal"],
        sat_sensor=sat_meta["sensor"],
        sat_capture=sat_meta["capture"],
        sat_cloud=sat_meta["cloud"],

        maritime_data=maritime,
        sectors=sectors,

        hide_sidebar=False
    )


@dashboard_bp.route("/facebook_snapshot")
def facebook_snapshot():

    sat_meta = get_latest_satellite_meta(
        30.0444,
        31.2357
    )

    maritime = get_maritime_intel()

    sectors = generate_dashboard_data()

    # 🌟 ADDED: Apply the same dynamic pipeline values for the snapshot view
    live_topic = "geopolitics"
    live_threat = "NONE"
    live_score = 6

    if os.path.exists("live_intel.json"):
        try:
            with open("live_intel.json", "r", encoding="utf-8") as f:
                pipeline_data = json.load(f)
                live_topic = pipeline_data.get("active_topic", live_topic)
                live_threat = pipeline_data.get("threat_level", live_threat).upper()
                live_score = pipeline_data.get("intel_score", live_score)
        except Exception as e:
            pass

    return render_template(
        "dashboard.html",

        project_title=config["project_title_en"],
        project_title_ar=config["project_title_ar"],

        profile_pic="/static/images/profile.png",

        signature_name=config["signature_name"],
        signature_project=config["signature_project_ar"],

        # 🌟 ADDED: Pass pipeline data to the snapshot views
        active_topic=live_topic,
        threat_level=live_threat,
        intel_score=live_score,

        sat_signal=sat_meta["signal"],
        sat_sensor=sat_meta["sensor"],
        sat_capture=sat_meta["capture"],
        sat_cloud=sat_meta["cloud"],

        maritime_data=maritime,
        sectors=sectors,

        hide_sidebar=True
    )
