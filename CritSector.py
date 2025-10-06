# Script Name: CritSector.py
#
# Original Author: Jordan Letourneau
#
# This python script  adds values to Criteria and Sector fields that will 
# be used in the final display and report of findings.
#
# Arguments: Input: feature class to be modified
#             Output: same as input, doesn't need to be specified in code          
#
#
# Created: June 2025

#Import arcpy and standard library modules
import arcpy, sys, os

# Get feature class from argument
Final = sys.argv[1]

# Add Criteria and Sector fields to input feature class
arcpy.AddField_management(Final, "Criteria", "TEXT", field_length=50)
arcpy.AddField_management(Final, "Sector", "TEXT", field_length=20)

# Process Criteria field
# Conflict only
rows = arcpy.UpdateCursor(Final, "CONFLICT = 1 AND NATURAL = 0")
for row in rows:
    row.Criteria = "Conflict"
    rows.updateRow(row)

# Natural only (Stream buffer or Floodplain Natural)
rows = arcpy.UpdateCursor(Final, "NATURAL = 1 AND CONFLICT = 0")
for row in rows:
    row.Criteria = "Natural"
    rows.updateRow(row)

# Both natural and conflict
rows = arcpy.UpdateCursor(Final, "NATURAL = 1 AND CONFLICT = 1")
for row in rows:
    row.Criteria = "Both"
    rows.updateRow(row)

# Process Sector field based on ZONE_CODE values (from your workflow log)
# Agriculture (A-1)
rows = arcpy.UpdateCursor(Final, "ZONE_CODE = 'A-1'")
for row in rows:
    row.Sector = "Agriculture"
    rows.updateRow(row)

# Commercial (B-1 or O-L)
rows = arcpy.UpdateCursor(Final, "ZONE_CODE IN ('B-1', 'O-L')")
for row in rows:
    row.Sector = "Commercial"
    rows.updateRow(row)

# Industrial (M-1 or M-2)
rows = arcpy.UpdateCursor(Final, "ZONE_CODE IN ('M-1', 'M-2')")
for row in rows:
    row.Sector = "Industrial"
    rows.updateRow(row)

# Residential (RPC, RM-1, or R-T)
rows = arcpy.UpdateCursor(Final, "ZONE_CODE IN ('RPC', 'RM-1', 'R-T')")
for row in rows:
    row.Sector = "Residential"
    rows.updateRow(row)

print("Successfully updated Criteria and Sector fields.")