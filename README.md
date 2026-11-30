# Discord Bot Assignment Tracker
 
A Discord bot that stores your assignments and due dates and posts a reminder every morning with what is due that day.

## The Problem
As a student, I and many others have many different assignments, exams, and deadlines to keep track of. It is easy to forget some of these things, and remembering to do them can be difficult. This discord bot that allows you to keep track of different assignments and deadlines, and can remind you at the beginning of the day so you know what you have to do for that day.

## How it works

### summary

Currently, users will interact with the bot using discord's slash commands. Each command has a different function, and is recieved and handled by bot.py. After being handled by the bot, information is then stored in the assignmentTracker, as well as stored in a data file to draw from if the bot ever goes offline. The /add command allows the user to add assignments, the /list command makes the bot list all the assignments it currently has, and the /remove command lets the user remove an assignment from the bots database. The /ping command also exists to test that the bot communication is working. 

The bot.py also contains a scheduler which, every day at 8am, will look to see if there are any assignments due that day. If there are, then the bot will ping the user in a specified channel and let them know what those assignments are.

One of the current limitations is that the bot only works on a per user basis, meaning that multiple users can't use the same instance of a bot in a shared server or it will conflate assignments between users. To add on to this, the ping is sent to a channel, instead of individual users. The bot must also be able to be run at 8am, otherwise the reminder will be skipped.
![System diagram](docs/Discord%20Bot%20Assignment%20Tracker%20Architecture.drawio.png)

### Tech Stack

- **Language:** Python for the main langauge to create the bot, as well as bash scripting for timing.
- **Libraries:** Discord.py library to interact with Discord API, python Time to manage dates and python File I/O to manage reading and writing files to save data.
- **External tools:** Discord API and Discord.

## Setup

In order to follow these steps, you will need to install Python 3.9 or higher, Git, and have a discord account to recieve the messages.
 
### 1. Clone the repository
 
The repository can be cloned into a folder of your choosing with the following command:

```bash
git clone https://github.com/as6200/Discord-Bot-Assignment-Tracker.git
```
 
### 2. Install the packages
The following packages will be necessary for the discord bot to work:
 
```bash
pip install discord.py python-dotenv tzdata
```
 
### 3. Create the Discord bot
 
1. Go to the [Discord Developer Portal](https://discord.com/developers/applications) and click "New Application".
2. Open the "Bot" tab, click "Reset Token", and copy the token.
3. On the same tab, go to "Privileged Gateway Intents", turn on "Message Content Intent", and save.
4. Open "OAuth2 > URL Generator". Under scopes select "bot" and "applications.commands". Under bot permissions select "View Channels" and "Send Messages".
5. Open the generated URL and add the bot to a server you manage.
### 4. Get the channel ID
 
In Discord, go to "User Settings" then "Advanced", and turn on "Developer Mode". Then right-click the channel where you want the daily reminders and choose "Copy Channel ID".
 
### 5. Create the `.env` file

In the project's root folder, create a new file named ".env" and put this in it:

```
DISCORD_TOKEN=your_bot_token
CHANNEL_ID=123456789012345678
```

Replace "your_bot_token" with the token you copied in step 3, and the number with the channel ID from step 4.
 
### 6. Run the bot
 
```bash
python src/bot.py
```
 
When it starts you should see:
 
```
Slash commands synced!
Logged in as AssignmentTracker#1234 (ID: 123456789012345678)
```

## Roadmap
 
- [x] Plan the project with an Eisenhower Matrix and architecture diagram
- [x] Create a basic Discord bot that connects to the Discord API and syncs slash commands
- [x] Add the "/ping" command
- [x] Add the "/add" command to add an assignment and due date
- [x] Build the "AssignmentTracker" class to hold assignments
- [x] Add the "/list" and "/remove" commands
- [x] Switch to a dictionary so each assignment name maps to its due date
- [x] Use real dates in "YYYY-MM-DD" format with input validation and a past-date check
- [x] Save assignments to "data/assignments.json" so they survive a restart
- [x] Add the daily 8:00 AM reminder
- [x] Update the README and system diagram to match the final code
- [ ] Per-user assignment lists and reminders
- [ ] Add descriptions to assignments
- [ ] Recurring assignments
- [ ] Edit assignments and due dates
- [ ] Mark assignments as complete
- [ ] Categories (assignments vs. exams)

## Demo
 
[Video walkthrough](https://drive.google.com/file/d/1HQA-nkMNthInyHqsNuyB5vb18KX38A_s/view?usp=sharing)


## Planning: Eisenhower Matrix

|                         | **Urgent** | **Not Urgent** |
|-------------------------|------------|----------------|
| **Important** | **Do (MVP)**<br><br>- Allow users to add an assignment and due date.<br>- Store assignments and due dates.<br>- Ping users every day with assignments due that day.<br>- Allow users to remove assignments. | **Schedule (V2.0+)**<br><br>- Allow users to add descriptions to assignments.<br>- Allow users to add recurring assignments (e.g., CS193 due every Sunday at 11:59 PM).<br>- Allow users to edit assignments and due dates.<br>- Allow users to mark assignments as complete.<br>- Add categories for different types of due dates (assignments vs. exams). |
| **Not Important** | **Delegate (Use a Library)**<br><br>- Use the Discord API to interact with Discord.<br>- Use premade schedulers to schedule the Discord bot.<br>- Use premade file-handling tools to write and save data. | **Delete (Cut It)**<br><br>- Allow users to customize the Discord bot's output.<br>- Allow users to change the daily ping time to align with their start of day.<br>- Add complex effects, animations, or design to bot messages. |

