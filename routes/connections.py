from ldap3 import Connection , Server , ALL
import os 
from app.Global_Catalog_Settings import gcSettings

def get_gc_connection():
    last_error = None
    for host in gcSettings.gc_server_list:
    
        try:
             server = Server(
             host,
             port=int(os.getenv("AD_GC_PORT")),
             get_info=None,
             use_ssl=False,
        #is_global_catalog=True
    )
             return Connection(
             server,
             user=os.getenv("AD_USER"),
             password=os.getenv("AD_PASSWORD"),
             auto_bind=True
    )
        except Exception as e:
          last_error = e
          continue
    raise RuntimeError(f"All GC servers failed: {last_error}")
        

def get_dc_connection():
    server = Server(
        os.getenv("AD_DC_HOST"),
        port=int(os.getenv("AD_DC_PORT")),
        use_ssl=False
    )
    return Connection(
        server,
        user=os.getenv("AD_USER"),
        password=os.getenv("AD_PASSWORD"),
        auto_bind=True
    )

def get_gc_connection_to_fetch_groups():
        server = Server(
        os.getenv("AD_GC_HOST_FOR_GROUPS"),
        port=int(os.getenv("AD_GC_PORT")),
        get_info=None,
        use_ssl=False,
        #is_global_catalog=True
    )
        return Connection(
        server,
        user=os.getenv("AD_USER"),
        password=os.getenv("AD_PASSWORD"),
        auto_bind=True
    )
   
