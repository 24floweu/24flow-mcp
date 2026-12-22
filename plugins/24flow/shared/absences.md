# Absences: dates, never the reason

Whether someone is sick, on vacation or away for another reason is personal data, and sickness is health data. Claude needs only the dates to answer questions about availability, capacity and timesheets.

## The rule

- **Never select, show or guess the type of an absence.** Do not put `sfy24__EmployeePlanning__c.sfy24__Type__c` or the type field of `sfy24__Time_Off__c` in a `SELECT` or `GROUP BY`, and do not describe an absence as sickness, vacation or leave. Say "absent" or "not available", with the dates.
- **Filter on the type, do not return it.** Use the type only in `WHERE`, so the result says that someone is absent, not why:
  - absences: `sfy24__Type__c IN ('VACATION','SICKNESS','OTHER')`
  - planned work: `sfy24__Type__c = 'DEFAULT'`
- **Do not filter on `sfy24__MainType__c`.** It exists only when Scheduling for MTO is installed, and it defaults to `Available`, so an absence saved without it looks like planned work.
- **This holds for every skill**, also when a planner view (`planned-work`) or a report would show the type, and when the user asks for it.

## When the user asks for the reason

"Who is sick today?", "is John on vacation?", "how many sick days did Assembly have?": answer who is absent and when, and add once: "I only show that someone is absent, not why. The reason is visible in 24Flow to people who may see it."

Counting absences per type (for example sick days per team) is not possible with this plugin. Offer the number of absent days per team or employee instead.
