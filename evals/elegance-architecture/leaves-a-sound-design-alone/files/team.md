# Team notes

- Two developers, who also run three other internal tools.
- Those tools are Django apps on PostgreSQL. They run on one virtual machine, with cron for nightly jobs and the company mail server for email.
- The company single sign-on already works with the other three apps. Its directory gives an app the name, employee number and email of everyone, interns included.
- About 25 loans go out in a normal week. The busiest day we expect is March 8, with about 40.
- The database is backed up to another site every night, and we test a restore each quarter.
