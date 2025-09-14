# main.py
from fastapi import FastAPI
from database import engine, Base
# routes
from routes import auth, fees, invoices, notices, results, student, teacher, subject, classes, admin

app = FastAPI(title="Mosdiq School Backend")

# create tables
Base.metadata.create_all(bind=engine)

# include routers (mount exactly by the route files in ./routes)
app.include_router(auth.router)
#app.include_router(fees.router)
#app.include_router(invoices.router)
app.include_router(notices.router)
app.include_router(results.router)
app.include_router(student.router)
app.include_router(teacher.router)
app.include_router(subject.router)
app.include_router(classes.router)
app.include_router(admin.router)

@app.get("/")
def root():
    return {"message": "Mosdiq backend running"}
