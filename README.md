# Tesla-Scraper
Steal data from tesla

make a new file called .env based off the env_template
configure your .env with supabase keys and emails
generate an app password in your google account and set it in .env
configure emails
run main.py (you can set the time intervals for email frequency, they are in seconds)
if blocked, let it chill for maybe an hour before rerunning (it might get temporarily flagged by bot detection systems)

**IMPORTANT**
to edit your filters you have to go to network bar in chrome dev tools. then set your filters and track the api call. when you find correct api call click copy as curl and paste that command in curl_command.txt