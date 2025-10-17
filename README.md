# Tesla-Scraper
Steal data from tesla

make a new file called .env based off the env_template
configure your .env with supabase keys and emails
generate an app password in your google account and set it in .env
configure emails
run main.py (you can set the time intervals for email frequency, they are in seconds)
if blocked, let it chill for maybe an hour before rerunning (it might get temporarily flagged by bot detection systems)

**IMPORTANT**
to edit your filters you can either directly edit the curl request in curl.py or go into chrome dev tools when you reload the page to trace the api call of your own filters