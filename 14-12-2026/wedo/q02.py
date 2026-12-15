equipment_codes={"MIC01","CAM02","TRP03"}
for i in equipment_codes:
    print(i)
equipment_codes.add("LGT04")
for i in equipment_codes:
    print(i)
equipment_codes.update({"CAB05","BAT06"})
for i in equipment_codes:
    print(i)
equipment_codes.remove("CAM02")
for i in equipment_codes:
    print(i)
equipment_codes.discard("MIX07")
for i in equipment_codes:
    print(i)

