from enum import Enum
class Role(str, Enum): 
    SuperAdmin = 'SuperAdmin'
    HQStaff = 'HQ_Staff'  
    CampusAdmin = 'Campus_Admin'
    CampusStaff = 'Campus_Staff'
