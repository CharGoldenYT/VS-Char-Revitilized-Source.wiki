import os,atexit,sys
from betterLogs import *
from commitToGithub import *

filname = getFilename()

try:
    os.mkdir('logs/')
except OSError as e:
    message = 'Error Creating Dir: "' + str(e) + '"'
    if message.endswith("file already exists: 'logs/'\""): message = None

create_logFile(filname, "<!-- Char's Wiki Sidebar & Footer Builder v0.1 -->")

print('Pulling from github!')

pullFromGithub()

print('Reading MD files!')

def getVer(verFile:str):
    version = open('wikiBuild/' + verFile)
    version = version.read()
    print(version)
    return version

dir = os.listdir()

validFiles:list[str] = []
fakeFiles:list[str] = []
invalidFiles:list[str] = ['_Footer.md', '_Sidebar.md', 'missingPage.md', 'sidebarOutput.md']

for file in dir:
    if file.endswith('.md'):
        if not validFiles.__contains__(file):
            validFiles.append(file)
    if file.endswith('.md.txt'):
        fakeFiles.append(file)


for file in invalidFiles:
    if validFiles.__contains__(file):
        validFiles.remove(file)

pageTitles:list[str] = []
pageLinks:list[str] = []
isSubLink:list[bool] = []

def convertToTitle(title:str):
    title = title.replace('<!--Title: ', '')
    title = title.replace('<!--Title:', '')
    title = title.replace('-->', '')
    print(title)
    return title

def fileToTitle(file:str):
    file = file.replace('.md', '')
    file = file.replace('-', ' ')
    print(file)
    return file

def missingPageToLink(page:str):
    page = page.replace('<!--Missing Page: ', '')
    page = page.replace('<!--Missing Page:', '')
    page = page.replace('-->', '')
    pageTitles.append(page)
    pageLinks.append('missingPage')

replaceSymbols = ['#', '`', '(', ')', ',']
def linkToLineLink(string:str):
    string = string.replace(' ', '-')
    for symbol in replaceSymbols:
        string = string.replace(symbol, '')
    string = '#' + string
    return string.replace('#-', '#')

def lineToLink(line:str):
    line = line.replace('# ', '')
    line = line.replace('#', '')
    line = line.replace('`', '')
    return line

print("Valid Files:")
for file in validFiles:
    if not (file.lower()).__contains__('home'):
        print('Creating Sidebar Link For: "' + file + '"')
        fileToRead = open(file); fileToRead = fileToRead.read()
        if not fileToRead.startswith('<!--Title') and not fileToRead.startswith('<!--exclude-->'):
            pageTitles.append(fileToTitle(file))
            print('Title: ' + fileToTitle(file))
            pageLinks.append(file.replace('.md', ''))
            isSubLink.append(False)
        for line in fileToRead.splitlines():
            if line.startswith('#'):
                if not line.__contains__('<!--exclude-->'):
                    print('Making Sidebar link for: "' + line + '"')
                    pageTitles.append(lineToLink(line))
                    pageLinks.append(file.replace('.md', '') + linkToLineLink(line))
                    print(file.replace('.md', '') + linkToLineLink(line))
                    isSubLink.append(True)
            if line.startswith('<!--Title: '):
                pageTitles.append(convertToTitle(line))
                print('Title: ' + convertToTitle(line))
                pageLinks.append(file.replace('.md', ''))
                isSubLink.append(False)
            if line.startswith('<!--Missing Page:'):
                missingPageToLink(line)
                isSubLink.append(True)
    if file.lower()== 'vs-char-revitalized-wiki-homepage.md':
        pageLinks.insert(0, 'vs-char-revitalized-wiki-homepage')
        pageTitles.insert(0, 'Home Page')
        isSubLink.insert(0, False)

print('Fake Files:')
for file in fakeFiles:
    print('Creating Sidebar Link For: "' + file + '"')
    fileToRead = open(file); fileToRead = fileToRead.read()
    print(fileToRead.splitlines().__len__())
    for line in fileToRead.splitlines():
            if line.startswith('<!--Title: '):
                pageTitles.append(convertToTitle(line))
                print('Title: ' + convertToTitle(line))
                pageLinks.append('missingPage')
                isSubLink.append(False)
            if line.startswith('<!--Missing Page:'):
                missingPageToLink(line)
                isSubLink.append(True)
    

finalFile = getVer('wikiTitle.txt') + '\n\n'

def constructPage(title:str, link:str, isSubLink:bool):
    linkStarter = '# '
    if isSubLink: linkStarter = ''
    return '> ' + linkStarter + '[' + title + ']' + '(' + link + ')'

missingPages:list[str] = []
isMissingSubLink:list[str] = []

for i in range(pageTitles.__len__()):
    print(i)
    print(pageTitles[i])
    print(pageLinks[i].lower())
    print(isSubLink[i])
    if pageLinks[i] == 'missingPage':
        missingPages.append(pageTitles[i])
        isMissingSubLink.append(isSubLink[i])
    finalFile += constructPage(pageTitles[i], pageLinks[i].lower(), isSubLink[i]) + '\n\n'

finalFile += ">[!NOTE]\n> Char's Wiki Sidebar v" + getVer('sidebarVersion.txt') + "\n\n>[!NOTE]\n> Generated by Char's Auto Sidebar Generator v" + getVer('generatorVer.txt')

print(finalFile)

check = input('does the final file look right? y/n ')
if check == 'y' or check == 'Y':
    file = open('_Sidebar.md', 'w')
    file.write(finalFile)
    file.close()
if check == 'n' or check == 'N':
    print('Damn, not writing anything')


finalFile = "# That link you clicked, is either invalid or doesn't exist! why not go back to the [Homepage](" + pageLinks[0] + ")\n\n### Current Links i have yet to write (If it looks greyed-out, its a sub link):\n\n"

for i in range(missingPages.__len__()):
    if isMissingSubLink[i]:
        finalFile += '> - ' + missingPages[i] + '\n\n'
    if not isMissingSubLink[i]:
        finalFile += '- ' + missingPages[i] + '\n\n'

finalFile += ">[!NOTE]\n> Generated by Char's Auto Sidebar Generator v" + getVer('generatorVer.txt')

print(finalFile)

check = input('does the final file look right? y/n ')
if check == 'y' or check == 'Y':
    file = open('missingPage.md', 'w')
    file.write(finalFile)
    file.close()


footer = '> VS Char Revitalized Wiki v'
footer += getVer('wikiVersion.txt')

check = input('does the final file look right? y/n ')
if check == 'y' or check == 'Y':
    file = open('_Footer.md', 'w')
    file.write(footer)
    file.close()

check = input('Push to github now? ')
if check == 'y' or check == 'Y':
    finalMsg = input('Commit Message: ')
    if finalMsg == '':finalMsg = 'none'
    pushToGithub(finalMsg)

def cleanup():
    import time
    log_info(filname, '[EXIT]: CLEANING UP', False)
    end_log(filname)
    print(bcolors.OKBLUE + 'Closing in 5 Seconds!')
    time.sleep(5)
    print("closing!" + bcolors.ENDC)
atexit.register(cleanup)