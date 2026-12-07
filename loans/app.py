"""HTTP entry point of the lending desk service."""
from fastapi import FastAPI

from loans.api import router as loans_router
from loans.catalogue.api import router as catalogue_router
from loans.membership.api import router as membership_router
from loans.branches.api import router as branches_router
from loans.transfers.api import router as transfers_router
from loans.acquisitions.api import router as acquisitions_router
from loans.accounts.api import router as accounts_router
from loans.stocktake.api import router as stocktake_router
from loans.programmes.api import router as programmes_router
from loans.digital.api import router as digital_router
from loans.interlending.api import router as interlending_router
from loans.volunteers.api import router as volunteers_router
from loans.homeservice.api import router as homeservice_router
from loans.localstudies.api import router as localstudies_router
from loans.schools.api import router as schools_router
from loans.statistics.api import router as statistics_router
from loans.facilities.api import router as facilities_router
from loans.publicpc.api import router as publicpc_router
from loans.suggestions.api import router as suggestions_router
from loans.bookclubs.api import router as bookclubs_router
from loans.shop.api import router as shop_router
from loans.outreach.api import router as outreach_router
from loans.rotation.api import router as rotation_router
from loans.events import reports_router

app = FastAPI(title="Wrenfold Loans")
app.include_router(loans_router, prefix="/loans")
app.include_router(catalogue_router, prefix="/catalogue")
app.include_router(membership_router, prefix="/membership")
app.include_router(branches_router, prefix="/branches")
app.include_router(transfers_router, prefix="/transfers")
app.include_router(acquisitions_router, prefix="/acquisitions")
app.include_router(accounts_router, prefix="/accounts")
app.include_router(stocktake_router, prefix="/stocktake")
app.include_router(programmes_router, prefix="/programmes")
app.include_router(digital_router, prefix="/digital")
app.include_router(interlending_router, prefix="/interlending")
app.include_router(volunteers_router, prefix="/volunteers")
app.include_router(homeservice_router, prefix="/homeservice")
app.include_router(localstudies_router, prefix="/localstudies")
app.include_router(schools_router, prefix="/schools")
app.include_router(statistics_router, prefix="/statistics")
app.include_router(facilities_router, prefix="/facilities")
app.include_router(publicpc_router, prefix="/publicpc")
app.include_router(suggestions_router, prefix="/suggestions")
app.include_router(bookclubs_router, prefix="/bookclubs")
app.include_router(shop_router, prefix="/shop")
app.include_router(outreach_router, prefix="/outreach")
app.include_router(rotation_router, prefix="/rotation")
app.include_router(reports_router)
