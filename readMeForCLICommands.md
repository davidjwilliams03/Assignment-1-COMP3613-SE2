# ✅ CLI Command Mapping

Case name: Initialize database  
    cli command: flask init  
    example: flask init  
    description: Drops tables, recreates schema, creates default admin bob.  

Case name: Seed database with sample data  
    cli command: flask seed  
    example: flask seed  
    description: Inserts admins (bob and alice), staff (carol, david, eve, ivan), rosters, shifts, reports.  

Case name: Drop database  
    cli command: flask drop-all  
    example: flask drop-all  
    description: Drops all tables from the database.  

Case name: Create a user  
    cli command: flask user create <username> <password> <usertype>  
    example: flask user create lex lexpass Staff  
    description: Creates a new user (Admin or Staff).  

Case name: Login simulation  
    cli command: flask user login <username> <password>  
    example: flask user login bob bobpass  
    description: Validates credentials, shows user ID and type.  

Case name: View all users  
    cli command: flask user list  
    example: flask user list   
    description: Lists all users.  

Case name: Create a roster  
    cli command: flask roster create <week_start> <week_end> <admin_id>  
    example: flask roster create 2025-09-01 2025-09-07 1  
    description: Creates roster owned by an admin.  

Case name: View all rosters   
    cli command: flask roster list  
    example: flask roster list  
    description: Prints roster details and shifts.  

Case name: Edit a roster  
    cli command: flask roster edit <roster_id> <week_start> <week_end>  
    example: flask roster edit 1 2025-09-08 2025-09-14  
    description: Updates start/end dates for a roster.  

Case name: Delete a roster  
    cli command: flask roster delete <roster_id>  
    example: flask roster delete 1  
    description: Removes a roster permanently.  

Case name: Create a shift  
    cli command: flask shift create <roster_id> <staff_id> <date> <start_time> <end_time>  
    example: flask shift create 1 3 2025-09-02 09:00 17:00  
    description: Creates a shift for a staff member in a roster.  

Case name: View all shifts  
    cli command: flask shift list  
    example: flask shift list  
    description: Lists all shifts.  

Case name: View shifts for a staff member  
    cli command: flask shift staff <staff_id>  
    example: flask shift staff 3  
    description: Shows all shifts assigned to staff ID.  

Case name: View shifts for staff in a specific roster  
    cli command: flask shift staffweek <staff_id> <roster_id>  
    example: flask shift staffweek 3 1  
    description: Shows only that staff’s shifts for the given roster.  

Case name: Create a report for a roster  
    cli command: flask report create <roster_id>  
    example: flask report create 1  
    description: Prints roster summary, worked/unworked shifts.  

Case name: List all reports  
    cli command: flask report list  
    example: flask report list  
    description: Shows all reports.  

Case name: Staff: Mark shift as worked  
    cli command: flask staff work-shift <username> <password> <shift_id> <actual_start> <actual_end>  
    example: flask staff work-shift carol carolpass 3 09:05 16:55  
    description: Marks the shift as worked with actual start/end times.  
