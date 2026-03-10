from fastapi import APIRouter, HTTPException, Query
from bson import ObjectId
from model import (
    StartupApplication, TeamMember, Client, Milestone,
    RoadmapFeature, LegalItem, FundraisingCampaign, Investor,
    Communication, Scheme,
    Opportunity, OpportunityApplication,
    Course,
)
from database import (
    profile_collection, team_collection, clients_collection,
    milestones_collection, roadmap_collection, legal_collection,
    campaigns_collection, investors_collection, communications_collection,
    schemes_collection,
    opportunities_collection,
    opp_applications_collection,
    courses_collection,
)

router = APIRouter()

def serialize(doc) -> dict:
    doc["_id"] = str(doc["_id"])
    return doc

def serialize_list(docs) -> list:
    return [serialize(d) for d in docs]

def require_email(email: str):
    if not email:
        raise HTTPException(400, "email query parameter is required")
    return email


# ══════════════════════════════════════════════════════════════
#  PROFILE
# ══════════════════════════════════════════════════════════════
@router.post("/startup")
def submit_startup(startup: StartupApplication):
    if profile_collection.find_one({"email": startup.email}):
        raise HTTPException(400, "Application with this email already exists.")
    result = profile_collection.insert_one(startup.model_dump())
    return {"message": "Startup application submitted successfully", "id": str(result.inserted_id)}

@router.get("/startup/by-email/{email}")
def get_startup_by_email(email: str):
    doc = profile_collection.find_one({"email": email})
    if not doc:
        raise HTTPException(404, "Startup not found")
    return serialize(doc)

@router.put("/startup")
def update_startup(data: StartupApplication):
    update_data = data.model_dump(exclude_unset=True)
    result = profile_collection.update_one({"email": data.email}, {"$set": update_data})
    if result.matched_count == 0:
        raise HTTPException(404, "Startup not found")
    return {"message": "Startup updated successfully"}

@router.delete("/startup/{email}")
def delete_startup(email: str):
    result = profile_collection.delete_one({"email": email})
    if result.deleted_count == 0:
        raise HTTPException(404, "Startup not found")
    return {"message": "Startup deleted successfully"}


# ══════════════════════════════════════════════════════════════
#  TEAM MANAGEMENT
# ══════════════════════════════════════════════════════════════
@router.get("/team")
def get_team(email: str = Query(..., description="Profile email of the user")):
    return serialize_list(team_collection.find({"userEmail": email}))

@router.post("/team")
def add_team_member(member: TeamMember):
    result = team_collection.insert_one(member.model_dump())
    return {"message": "Team member added", "id": str(result.inserted_id)}

@router.put("/team/{member_id}")
def update_team_member(member_id: str, member: TeamMember):
    result = team_collection.update_one(
        {"_id": ObjectId(member_id)},
        {"$set": member.model_dump(exclude_unset=True)}
    )
    if result.matched_count == 0:
        raise HTTPException(404, "Team member not found")
    return {"message": "Team member updated"}

@router.delete("/team/{member_id}")
def delete_team_member(member_id: str):
    result = team_collection.delete_one({"_id": ObjectId(member_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Team member not found")
    return {"message": "Team member deleted"}


# ══════════════════════════════════════════════════════════════
#  MY CLIENTS
# ══════════════════════════════════════════════════════════════
@router.get("/clients")
def get_clients(email: str = Query(..., description="Profile email of the user")):
    return serialize_list(clients_collection.find({"userEmail": email}))

@router.post("/clients")
def add_client(client: Client):
    result = clients_collection.insert_one(client.model_dump())
    return {"message": "Client added", "id": str(result.inserted_id)}

@router.put("/clients/{client_id}")
def update_client(client_id: str, client: Client):
    result = clients_collection.update_one(
        {"_id": ObjectId(client_id)},
        {"$set": client.model_dump(exclude_unset=True)}
    )
    if result.matched_count == 0:
        raise HTTPException(404, "Client not found")
    return {"message": "Client updated"}

@router.delete("/clients/{client_id}")
def delete_client(client_id: str):
    result = clients_collection.delete_one({"_id": ObjectId(client_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Client not found")
    return {"message": "Client deleted"}


# ══════════════════════════════════════════════════════════════
#  MILESTONE TRACKING
# ══════════════════════════════════════════════════════════════
@router.get("/milestones")
def get_milestones(email: str = Query(..., description="Profile email of the user")):
    return serialize_list(milestones_collection.find({"userEmail": email}))

@router.post("/milestones")
def add_milestone(milestone: Milestone):
    result = milestones_collection.insert_one(milestone.model_dump())
    return {"message": "Milestone added", "id": str(result.inserted_id)}

@router.put("/milestones/{milestone_id}")
def update_milestone(milestone_id: str, milestone: Milestone):
    result = milestones_collection.update_one(
        {"_id": ObjectId(milestone_id)},
        {"$set": milestone.model_dump(exclude_unset=True)}
    )
    if result.matched_count == 0:
        raise HTTPException(404, "Milestone not found")
    return {"message": "Milestone updated"}

@router.delete("/milestones/{milestone_id}")
def delete_milestone(milestone_id: str):
    result = milestones_collection.delete_one({"_id": ObjectId(milestone_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Milestone not found")
    return {"message": "Milestone deleted"}


# ══════════════════════════════════════════════════════════════
#  PRODUCT ROADMAP
# ══════════════════════════════════════════════════════════════
@router.get("/roadmap")
def get_roadmap(email: str = Query(..., description="Profile email of the user")):
    return serialize_list(roadmap_collection.find({"userEmail": email}))

@router.post("/roadmap")
def add_feature(feature: RoadmapFeature):
    result = roadmap_collection.insert_one(feature.model_dump())
    return {"message": "Feature added", "id": str(result.inserted_id)}

@router.put("/roadmap/{feature_id}")
def update_feature(feature_id: str, feature: RoadmapFeature):
    result = roadmap_collection.update_one(
        {"_id": ObjectId(feature_id)},
        {"$set": feature.model_dump(exclude_unset=True)}
    )
    if result.matched_count == 0:
        raise HTTPException(404, "Feature not found")
    return {"message": "Feature updated"}

@router.delete("/roadmap/{feature_id}")
def delete_feature(feature_id: str):
    result = roadmap_collection.delete_one({"_id": ObjectId(feature_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Feature not found")
    return {"message": "Feature deleted"}


# ══════════════════════════════════════════════════════════════
#  LEGAL COMPLIANCE
# ══════════════════════════════════════════════════════════════
@router.get("/legal")
def get_legal(email: str = Query(..., description="Profile email of the user")):
    return serialize_list(legal_collection.find({"userEmail": email}))

@router.post("/legal")
def add_legal(item: LegalItem):
    result = legal_collection.insert_one(item.model_dump())
    return {"message": "Legal item added", "id": str(result.inserted_id)}

@router.put("/legal/{item_id}")
def update_legal(item_id: str, item: LegalItem):
    result = legal_collection.update_one(
        {"_id": ObjectId(item_id)},
        {"$set": item.model_dump(exclude_unset=True)}
    )
    if result.matched_count == 0:
        raise HTTPException(404, "Legal item not found")
    return {"message": "Legal item updated"}

@router.delete("/legal/{item_id}")
def delete_legal(item_id: str):
    result = legal_collection.delete_one({"_id": ObjectId(item_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Legal item not found")
    return {"message": "Legal item deleted"}


# ══════════════════════════════════════════════════════════════
#  FUNDRAISING — CAMPAIGNS
# ══════════════════════════════════════════════════════════════
@router.get("/fundraising/campaigns")
def get_campaigns(email: str = Query(..., description="Profile email of the user")):
    return serialize_list(campaigns_collection.find({"userEmail": email}))

@router.post("/fundraising/campaigns")
def add_campaign(campaign: FundraisingCampaign):
    result = campaigns_collection.insert_one(campaign.model_dump())
    return {"message": "Campaign added", "id": str(result.inserted_id)}

@router.put("/fundraising/campaigns/{campaign_id}")
def update_campaign(campaign_id: str, campaign: FundraisingCampaign):
    result = campaigns_collection.update_one(
        {"_id": ObjectId(campaign_id)},
        {"$set": campaign.model_dump(exclude_unset=True)}
    )
    if result.matched_count == 0:
        raise HTTPException(404, "Campaign not found")
    return {"message": "Campaign updated"}

@router.delete("/fundraising/campaigns/{campaign_id}")
def delete_campaign(campaign_id: str):
    result = campaigns_collection.delete_one({"_id": ObjectId(campaign_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Campaign not found")
    return {"message": "Campaign deleted"}


# ══════════════════════════════════════════════════════════════
#  FUNDRAISING — INVESTORS
# ══════════════════════════════════════════════════════════════
@router.get("/fundraising/investors")
def get_investors(email: str = Query(..., description="Profile email of the user")):
    return serialize_list(investors_collection.find({"userEmail": email}))

@router.post("/fundraising/investors")
def add_investor(investor: Investor):
    result = investors_collection.insert_one(investor.model_dump())
    return {"message": "Investor added", "id": str(result.inserted_id)}

@router.put("/fundraising/investors/{investor_id}")
def update_investor(investor_id: str, investor: Investor):
    result = investors_collection.update_one(
        {"_id": ObjectId(investor_id)},
        {"$set": investor.model_dump(exclude_unset=True)}
    )
    if result.matched_count == 0:
        raise HTTPException(404, "Investor not found")
    return {"message": "Investor updated"}

@router.delete("/fundraising/investors/{investor_id}")
def delete_investor(investor_id: str):
    result = investors_collection.delete_one({"_id": ObjectId(investor_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Investor not found")
    return {"message": "Investor deleted"}


# ══════════════════════════════════════════════════════════════
#  FUNDRAISING — COMMUNICATIONS
# ══════════════════════════════════════════════════════════════
@router.get("/fundraising/communications")
def get_communications(email: str = Query(..., description="Profile email of the user")):
    return serialize_list(communications_collection.find({"userEmail": email}))

@router.post("/fundraising/communications")
def add_communication(comm: Communication):
    result = communications_collection.insert_one(comm.model_dump())
    return {"message": "Communication added", "id": str(result.inserted_id)}

@router.put("/fundraising/communications/{comm_id}")
def update_communication(comm_id: str, comm: Communication):
    result = communications_collection.update_one(
        {"_id": ObjectId(comm_id)},
        {"$set": comm.model_dump(exclude_unset=True)}
    )
    if result.matched_count == 0:
        raise HTTPException(404, "Communication not found")
    return {"message": "Communication updated"}

@router.delete("/fundraising/communications/{comm_id}")
def delete_communication(comm_id: str):
    result = communications_collection.delete_one({"_id": ObjectId(comm_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Communication not found")
    return {"message": "Communication deleted"}


# ══════════════════════════════════════════════════════════════
#  DASHBOARD — aggregated summary  (email-scoped)
# ══════════════════════════════════════════════════════════════
@router.get("/dashboard/summary")
def dashboard_summary(email: str = Query(..., description="Profile email of the user")):
    from datetime import datetime

    q = {"userEmail": email}   # all queries scoped to this email

    total_members = team_collection.count_documents(q)

    dept_pipeline = [
        {"$match": q},
        {"$group": {"_id": "$dept", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}}
    ]
    dept_counts  = list(team_collection.aggregate(dept_pipeline))
    team_by_dept = {d["_id"]: d["count"] for d in dept_counts if d["_id"]}

    total_milestones = milestones_collection.count_documents(q)
    completed_ms     = milestones_collection.count_documents({**q, "status": "Completed"})
    in_progress_ms   = milestones_collection.count_documents({**q, "status": "In Progress"})
    pending_ms       = total_milestones - completed_ms - in_progress_ms

    upcoming_milestones = list(
        milestones_collection.find({**q, "status": {"$ne": "Completed"}})
        .sort("dueDate", 1).limit(4)
    )
    upcoming_tasks = [
        {"task": m.get("title",""), "date": m.get("dueDate",""), "priority": m.get("priority","Medium"), "status": m.get("progress", 0)}
        for m in upcoming_milestones
    ]

    total_legal      = legal_collection.count_documents(q)
    completed_legal  = legal_collection.count_documents({**q, "status": "Completed"})
    compliance_score = round((completed_legal / total_legal * 100) if total_legal else 0)

    active_clients = clients_collection.count_documents({**q, "status": "Active"})

    campaigns    = list(campaigns_collection.find(q))
    total_raised = sum(c.get("raisedAmount", 0) for c in campaigns)
    total_target = sum(c.get("targetAmount", 0) for c in campaigns)

    now = datetime.now()
    monthly_labels, monthly_raised, monthly_target = [], [], []
    month_names = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    for i in range(5, -1, -1):
        m = (now.month - i - 1) % 12
        monthly_labels.append(month_names[m])
        year  = now.year if (now.month - i) > 0 else now.year - 1
        month = ((now.month - i - 1) % 12 + 1)
        key   = f"{year}-{month:02d}"
        monthly_raised.append(round(sum(c.get("raisedAmount",0) for c in campaigns if c.get("createdDate","")[:7]==key) / 1_000_000, 2))
        monthly_target.append(round(sum(c.get("targetAmount",0) for c in campaigns if c.get("createdDate","")[:7]==key) / 1_000_000, 2))

    active_projects = roadmap_collection.count_documents({**q, "status": "In Development"})

    activities = []
    latest_camp = campaigns_collection.find_one(q, sort=[("_id",-1)])
    if latest_camp:
        activities.append({"type":"funding","title":f"Campaign: {latest_camp.get('productName','')}","desc":f"Target ₹{latest_camp.get('targetAmount',0):,} | Raised ₹{latest_camp.get('raisedAmount',0):,}","time":latest_camp.get("createdDate","Recently")})

    latest_team = team_collection.find_one(q, sort=[("_id",-1)])
    if latest_team:
        activities.append({"type":"team","title":f"{latest_team.get('firstName','')} {latest_team.get('lastName','')} joined","desc":f"{latest_team.get('dept','')} — {latest_team.get('role','')}","time":latest_team.get("date","Recently")})

    latest_ms = milestones_collection.find_one({**q,"status":"Completed"}, sort=[("_id",-1)])
    if latest_ms:
        activities.append({"type":"milestone","title":f"Milestone completed: {latest_ms.get('title','')}","desc":f"Category: {latest_ms.get('category','')} | Priority: {latest_ms.get('priority','')}","time":latest_ms.get("dueDate","Recently")})

    latest_client = clients_collection.find_one(q, sort=[("_id",-1)])
    if latest_client:
        activities.append({"type":"client","title":f"Client: {latest_client.get('company','')}","desc":f"{latest_client.get('project','')} — {latest_client.get('status','')}","time":latest_client.get("startDate","Recently")})

    return {
        "totalFunding":    total_raised,
        "targetFunding":   total_target,
        "activeProjects":  active_projects,
        "teamMembers":     total_members,
        "milestones":      {"total":total_milestones,"completed":completed_ms,"inProgress":in_progress_ms,"pending":pending_ms},
        "complianceScore": compliance_score,
        "activeClients":   active_clients,
        "teamByDept":      team_by_dept,
        "fundingChart":    {"labels":monthly_labels,"raised":monthly_raised,"target":monthly_target},
        "recentActivity":  activities,
        "upcomingTasks":   upcoming_tasks,
    }


# ══════════════════════════════════════════════════════════════
#  SCHEMES  (global — no email scoping)
# ══════════════════════════════════════════════════════════════
@router.get("/schemes")
def get_schemes(category: str = None):
    query = {}
    if category:
        query["category"] = category
    return serialize_list(schemes_collection.find(query))

@router.get("/schemes/categories")
def get_scheme_categories():
    pipeline = [{"$group":{"_id":"$category","count":{"$sum":1}}},{"$sort":{"_id":1}}]
    result = list(schemes_collection.aggregate(pipeline))
    return [{"category": r["_id"], "count": r["count"]} for r in result]

@router.post("/schemes")
def add_scheme(scheme: Scheme):
    result = schemes_collection.insert_one(scheme.model_dump())
    return {"message": "Scheme added", "id": str(result.inserted_id)}

@router.put("/schemes/{scheme_id}")
def update_scheme(scheme_id: str, scheme: Scheme):
    result = schemes_collection.update_one({"_id": ObjectId(scheme_id)}, {"$set": scheme.model_dump(exclude_unset=True)})
    if result.matched_count == 0:
        raise HTTPException(404, "Scheme not found")
    return {"message": "Scheme updated"}

@router.delete("/schemes/{scheme_id}")
def delete_scheme(scheme_id: str):
    result = schemes_collection.delete_one({"_id": ObjectId(scheme_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Scheme not found")
    return {"message": "Scheme deleted"}


# ══════════════════════════════════════════════════════════════
#  OPPORTUNITIES  (global listings — admin CRUD + public read)
# ══════════════════════════════════════════════════════════════



# ══════════════════════════════════════════════════════════════
#  OPPORTUNITY APPLICATIONS  (per-user — tracks what user applied to)
# ══════════════════════════════════════════════════════════════

@router.get("/opportunities/applications/my")
def get_my_applications(email: str = Query(...)):
    """Return all applications for the logged-in user."""
    require_email(email)
    return serialize_list(opp_applications_collection.find({"userEmail": email}))



@router.put("/opportunities/applications/{app_id}")
def update_application(app_id: str, app: OpportunityApplication):
    """Update status or notes on an application."""
    result = opp_applications_collection.update_one(
        {"_id": ObjectId(app_id), "userEmail": app.userEmail},
        {"$set": app.model_dump(exclude_unset=True)}
    )
    if result.matched_count == 0:
        raise HTTPException(404, "Application not found")
    return {"message": "Application updated"}


@router.delete("/opportunities/applications/{app_id}")
def delete_application(app_id: str, email: str = Query(...)):
    """Remove an application (withdraw)."""
    result = opp_applications_collection.delete_one({
        "_id": ObjectId(app_id),
        "userEmail": email
    })
    if result.deleted_count == 0:
        raise HTTPException(404, "Application not found")
    return {"message": "Application withdrawn"}


@router.get("/opportunities/applications/stats")
def get_application_stats(email: str = Query(...)):
    """Summary stats for the user's applications dashboard."""
    require_email(email)
    pipeline = [
        {"$match": {"userEmail": email}},
        {"$group": {"_id": "$status", "count": {"$sum": 1}}}
    ]
    result = list(opp_applications_collection.aggregate(pipeline))
    stats = {r["_id"]: r["count"] for r in result}
    total = opp_applications_collection.count_documents({"userEmail": email})
    return {
        "total":       total,
        "applied":     stats.get("Applied", 0),
        "shortlisted": stats.get("Shortlisted", 0),
        "offered":     stats.get("Offered", 0),
        "rejected":    stats.get("Rejected", 0),
    }





# ══════════════════════════════════════════════════════════════
#  COURSES  (scoped by userEmail — real data only, no seed)
# ══════════════════════════════════════════════════════════════

@router.get("/courses")
def get_courses():
    """GET /api/courses — returns all courses from DB"""
    courses = []
    for c in courses_collection.find():
        c["_id"] = str(c["_id"])
        courses.append(c)
    return courses

@router.post("/courses")
def create_course(course: Course):
    result = courses_collection.insert_one(course.model_dump())
    return {"message": "Course added successfully", "id": str(result.inserted_id)}

@router.put("/courses/{course_id}")
def update_course(course_id: str, course: Course):
    result = courses_collection.update_one(
        {"_id": ObjectId(course_id)},
        {"$set": course.model_dump()}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"message": "Course updated successfully"}

@router.delete("/courses/{course_id}")
def delete_course(course_id: str):
    result = courses_collection.delete_one({"_id": ObjectId(course_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"message": "Course deleted successfully"}


# ══════════════════════════════════════════════════════════════
#  OPPORTUNITIES
# ══════════════════════════════════════════════════════════════

@router.get("/opportunities")
def get_all_opportunities(type: str = None, location: str = None):
    """GET /api/opportunities  — optionally filter by ?type= or ?location="""
    query = {}
    if type:     query["type"]     = type
    if location: query["location"] = location
    return serialize_list(opportunities_collection.find(query))


@router.get("/opportunities/{opp_id}")
def get_opportunity(opp_id: str):
    doc = opportunities_collection.find_one({"_id": ObjectId(opp_id)})
    if not doc:
        raise HTTPException(404, "Opportunity not found")
    doc["_id"] = str(doc["_id"])
    return doc


@router.post("/opportunities")
def add_opportunity(opp: Opportunity):
    result = opportunities_collection.insert_one(opp.model_dump())
    return {"message": "Opportunity added", "id": str(result.inserted_id)}


@router.put("/opportunities/{opp_id}")
def update_opportunity(opp_id: str, opp: Opportunity):
    result = opportunities_collection.update_one(
        {"_id": ObjectId(opp_id)}, {"$set": opp.model_dump()})
    if result.matched_count == 0:
        raise HTTPException(404, "Opportunity not found")
    return {"message": "Opportunity updated"}


@router.delete("/opportunities/{opp_id}")
def delete_opportunity(opp_id: str):
    result = opportunities_collection.delete_one({"_id": ObjectId(opp_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Opportunity not found")
    return {"message": "Opportunity deleted"}


# ── Applications ───────────────────────────────────────────────

@router.post("/opportunities/applications")
def apply_to_opportunity(data: dict):
    """Submit an application. Prevents duplicates by opportunityId + applicantEmail."""
    existing = opp_applications_collection.find_one({
        "opportunityId":  data.get("opportunityId"),
        "applicantEmail": data.get("applicantEmail"),
    })
    if existing:
        raise HTTPException(400, "You have already applied to this opportunity")
    data["appliedOn"] = data.get("appliedOn", "")
    data["status"]    = data.get("status", "Applied")
    result = opp_applications_collection.insert_one(data)
    return {"message": "Application submitted successfully", "id": str(result.inserted_id)}


@router.get("/opportunities/applications/my")
def get_my_applications(email: str = Query(...)):
    """GET /api/opportunities/applications/my?email=user@example.com"""
    apps = []
    for a in opp_applications_collection.find({"applicantEmail": email}):
        a["_id"] = str(a["_id"])
        apps.append(a)
    return apps


# ══════════════════════════════════════════════════════════════
#  INTERNSHIPS
# ══════════════════════════════════════════════════════════════
from database import internships_collection, jobs_collection, projects_collection

@router.get("/internships")
def get_all_internships():
    return serialize_list(internships_collection.find())

@router.get("/internships/{item_id}")
def get_internship(item_id: str):
    doc = internships_collection.find_one({"_id": ObjectId(item_id)})
    if not doc: raise HTTPException(404, "Not found")
    doc["_id"] = str(doc["_id"]); return doc

@router.post("/internships/apply")
def apply_internship(data: dict):
    data["appliedOn"] = data.get("appliedOn", "")
    result = internships_collection.database["internship_applications"].insert_one(data)
    return {"message": "Application submitted", "id": str(result.inserted_id)}


# ══════════════════════════════════════════════════════════════
#  PART-TIME JOBS
# ══════════════════════════════════════════════════════════════

@router.get("/jobs")
def get_all_jobs():
    return serialize_list(jobs_collection.find())

@router.get("/jobs/{item_id}")
def get_job(item_id: str):
    doc = jobs_collection.find_one({"_id": ObjectId(item_id)})
    if not doc: raise HTTPException(404, "Not found")
    doc["_id"] = str(doc["_id"]); return doc

@router.post("/jobs/apply")
def apply_job(data: dict):
    result = jobs_collection.database["job_applications"].insert_one(data)
    return {"message": "Application submitted", "id": str(result.inserted_id)}


# ══════════════════════════════════════════════════════════════
#  PROJECTS
# ══════════════════════════════════════════════════════════════

@router.get("/projects")
def get_all_projects():
    return serialize_list(projects_collection.find())

@router.get("/projects/{item_id}")
def get_project(item_id: str):
    doc = projects_collection.find_one({"_id": ObjectId(item_id)})
    if not doc: raise HTTPException(404, "Not found")
    doc["_id"] = str(doc["_id"]); return doc

@router.post("/projects/apply")
def apply_project(data: dict):
    result = projects_collection.database["project_applications"].insert_one(data)
    return {"message": "Proposal submitted", "id": str(result.inserted_id)}