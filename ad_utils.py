from ldap3 import Server, Connection, MODIFY_ADD, MODIFY_DELETE, MODIFY_REPLACE , ALL ,SUBTREE
from ldap3.utils.conv import escape_filter_chars
from ldap3.core.exceptions import LDAPException
import os
from app.build_filters import build_filters
from app.routes.connections import get_dc_connection, get_gc_connection , get_gc_connection_to_fetch_groups
from app.Global_Catalog_Settings import gcSettings


'''#AD_GC_HOST = os.getenv("AD_GC_HOST")
AD_USER = os.getenv("AD_USER")
AD_PASSWORD = os.getenv("AD_PASSWORD")
BASE_DN= os.getenv("BASE_DN")
GROUP_BASE_DN=os.getenv("GROUP_BASE_DN")
AD_DC_HOST = os.getenv("AD_DC_HOST")'''
#AD_GC_HOST_FOR_GROUPS = os.getenv("AD_GC_HOST_FOR_GROUPS")


def get_connection():
    last_error = None
    for host in gcSettings.gc_server_list:
        try:
           server = Server(host, get_info=ALL)
           conn = Connection(server, user=gcSettings.AD_USER, password=gcSettings.AD_PASSWORD, auto_bind=True)
           return conn
        except Exception as e:
            last_error = e
            continue
    raise RuntimeError(f"All GC servers failed: {last_error}")


def remove_user_from_group(username: str, group_cn:str) -> bool:
    """
    Remove a user from an AD group using a fixed base DN.
    """
    #BASE_DN = os.getenv("BASE_DN")  # DC=za,DC=if,DC=atcsg,DC=net
    

    #user_dn = debug_gc(username)
    user_dn = find_user_dn(username)
    
    if not user_dn:
        print("❌ User not found:", username)
        conn.unbind()
        return "User not found"
    
    group_dn = find_group_dn(group_cn)
    if not group_dn:
        print("group not found",group_cn)
        return False
    
    conn = get_dc_connection()
    #user_dn = conn.entries
    #group_dn = conn.entries
    #print(user_dn)
    #print(group_dn)
    #check if user is present in group
    #if user_dn in group_dn:
    success = conn.modify(group_dn,{"member": [(MODIFY_DELETE, [user_dn])]})
    print("Modify result:", success)
    if success:
        return "User removed from group successfully"
    else:
        return "Failed to remove user from group as user may have been already deleted manually or user was not added to group."
    
    print("LDAP result:", conn.result)
    #else:
    #return "User may have been deleted manually from AD or not added to group as user not found in group" 
    conn.unbind()  
    
    

def add_user_to_group(username: str, group_cn: str) -> bool:
    """
    Add a user to a group in AD using a fixed base DN.
    """
    # Search for user
    user_dn = find_user_dn(username)
    #user_dn = debug_gc(username)
    if not user_dn:
        print("user not found", username)
        return False
    
    group_dn = find_group_dn(group_cn)
    if not group_dn:
        print("group not found",group_cn)
        return False

    conn = get_dc_connection()
    #group_dn = conn.entries
    # Add user to group
    if user_dn in group_dn:
       return "User already present in group"
    else:
       success = conn.modify(group_dn, {"member": [(MODIFY_ADD, [user_dn])]})
    
    print("Modify result:", success)
    print(conn.result)

    conn.unbind()
    return success

def get_all_groups():
    """
    Fetch all groups from AD under the exact BASE_DN.
    Returns a list of group common names (CNs).
    """
    conn = get_gc_connection_to_fetch_groups()
    ad_gc_host_for_groups = os.getenv('AD_GC_HOST_FOR_GROUPS')
    print(ad_gc_host_for_groups)
    all_groups = []
    base_dn = os.getenv('GROUP_BASE_DN')

    print("Searching in group base:", base_dn)

    conn.search(
        search_base=base_dn,
        search_filter="(objectCategory=group)",
        search_scope=SUBTREE,
        attributes=['cn']
    )

    print(f"Entries found: {len(conn.entries)}")
    
    for entry in conn.entries:
        cn = entry.cn.value
        if cn:
            all_groups.append(cn)
            print("Found group:", cn)

    conn.unbind()
    print("All groups collected:", all_groups)
    return sorted(all_groups)


def find_user_dn(username: str):
    #filters = build_filters(username)
    user_filter = f'(&(objectClass=person)(sAMAccountName={username}))'
    conn = get_gc_connection()
    if not conn:
        return None
    base_dn = "DC=if,DC=atcsg,DC=net"
    print(base_dn)
    
    #for f in filters:
        #print("LDAP FILTER:",f)
    conn.search(
        search_base=base_dn,
        search_filter=user_filter,
        #search_filter=["?(objectClass=user)"]
        search_scope=SUBTREE,
        attributes=["distinguishedName"]
    ) 

    print("Entries found:", len(conn.entries))
    print(conn.entries[0].distinguishedName.value)
    '''if int(len(conn.entries)) > 0 :
        for entry in conn.entries:
         if entry == username:
           return entry
         else :
           raise ValueError(f"User '{username}' not found in Active Directory")
    else :
        return None'''
    conn.unbind()
    username = conn.entries[0].distinguishedName.value
    return username
   


def find_group_dn(group_cn: str) -> str | None:
    conn = get_gc_connection()
    #base_dn = os.getenv("GROUP_BASE_DN")
    base_dn = "DC=za,DC=if,DC=atcsg,DC=net"
    
    
    conn.search(
        search_base=base_dn,
        search_filter=f"(cn={group_cn})",
        search_scope=SUBTREE,
        attributes=["distinguishedName"]
    )

    if not conn.entries:
        conn.unbind()
        return None

    group_dn = conn.entries[0].distinguishedName.value
    conn.unbind()
    return group_dn

def debug_gc(username):
    conn = get_gc_connection()
    base_dn = "DC=za,DC=if,DC=atcsg,DC=net"

    conn.search(
        search_base=base_dn,
        search_filter="(objectClass=user)",
        search_scope=SUBTREE,
        attributes=["distinguishedName"]
    )

    print("Total users found:", len(conn.entries))
    for e in conn.entries[:5]:
        print(e.distinguishedName)
        

    dn = conn.entries[0].distinguishedName.value
    conn.unbind()
    return dn


