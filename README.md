# HR Attrition Pipeline
Cleans a messy HR CSV and reports attrition by department and overtime.

## Run
    pip install -r requirements.txt
    python -m src.main
    pytest

## Findings
Overall attrition is 13.6%.
Overtime is the strongest driver: 22% attrition for employees working overtime vs 9.0% for those who don't, about 2.5x higher.
Departments are similar: Sales is highet with 14.1% and IT lowest at 12.9%, so departments matter little.
Low satisfaction (1-2) shows higher attrition (18.5% and 15.7%) than 3-4 (8.7% and 11.0%).
Employees who left have a slightly lower median income (4,820 vs 5,085).

