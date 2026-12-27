"""Local demo only; never expose as an authentication service."""
import os,sys,datetime,jwt
if __name__=="__main__":
    role=sys.argv[1] if len(sys.argv)>1 else "employee"
    tenant=sys.argv[2] if len(sys.argv)>2 else "demo"
    now=datetime.datetime.now(datetime.timezone.utc)
    print(jwt.encode({"sub":"demo-user","tenant":tenant,"roles":[role],"iss":"rag-auth","aud":"rag-api","exp":now+datetime.timedelta(minutes=15)},os.environ["JWT_SECRET"],algorithm="HS256"))
