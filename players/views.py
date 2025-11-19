from django.shortcuts import render
from collections import namedtuple
from django.http import HttpResponse
from django.template import loader
from .models import Golfers
from .models import Golfscores
from .models import Holescores
import re

def players(request):
	item  = namedtuple('item',['id','name','index','handicaps','email'])
	players = Golfers.objects.filter(active=1).order_by('lastname')
	playerList = []
	for player in players:
		one = item(id = player.idgolfers,
			name=player.firstname + " " + player.lastname  , 
			index = player.gindex,
			handicaps = getHandicaps(player.gindex),
			email = player.emailaddr)
		playerList.append(one)
	return render(request, 'show_golfers.html', {'golfers': playerList})

def getHandicaps(index):
	rd = str(round(index*(117/113)+(64.7-72)))
	grn = str(round(index*(124/113)+(67.3-72)))
	wht = str(round(index*(127/113)+(69.2-72)))
	blu = str(round(index*(136/113)+(71.4-72)))
	yel = str(round(index*(139/113)+(72.9-72)))
	combined_string = rd + "," + grn + "," + wht + "," + blu + "," + yel
	return combined_string

def history(request, id):
	player = Golfers.objects.get(idgolfers=id)
	name=player.firstname + " " + player.lastname 
	scores = Golfscores.objects.filter(idgolfer=id).filter(scoredate__gt='2025-06-01').order_by('-scoredate')

	#scores= Golfscores.objects.raw("SELECT * FROM `golfscores` WHERE idGolfer = %s AND scoredate > '2025-01-01' Order By scoreDate DESC",[id])
	scoreList = []
	item  = namedtuple('item',['date','tee','score','handicap','net'])
	for score in scores:
		one = item(date = score.scoredate,
			tee = getTeeColor(score.tee),
			score = score.score,
			handicap = score.handicap,
			net = score.score-score.handicap)
		scoreList.append(one)
	data = {
		'name':name,
		'scores': scoreList
	}
	return render(request, 'show_scores.html', data)

def getTeeColor(tee):
	switcher = {
        0: "???",
        1: "White",
        2: "Blue",
        3: "Green" ,
        4: "Gold",
        5: "Grn/Red",
        6: "Men Red" ,
        7: "Ladies Green",
        8: "Ladies Red" ,
    }
	return switcher.get(tee, "???")
def detail(request, id):
	player = Golfers.objects.get(idgolfers=id)
	name=player.firstname + " " + player.lastname 
	scores = Golfscores.objects.filter(idgolfer=id).filter(scoredate__gt='2025-01-01').order_by('-scoredate')
	idList = []
	roundHoleList = []
	roundSplitList = []
	holeFoundList = []
	item  = namedtuple('item',['date','front','back','total','tee','h1','h2','h3','h4','h5','h6',
		'h7','h8','h9','h10','h11','h12','h13','h14','h15','h16','h17','h18']) 

	for score in scores:
		date = score.scoredate
		tee = getTeeColor(score.tee)
		id = score.idscore
		try:
			holeInstance = Holescores.objects.get(idscore=id)
			scorearray = holeInstance.scorearray
		except holeInstance.DoesNotExist:
			continue
		roundSplit = re.findall(r"\"\d\"+", scorearray)
		front9 = 0
		back9 = 0
		total18 = 0
		for index in range(9):
			front9 += int(roundSplit[index][1])
		for index in range(9,18):
			back9 += int(roundSplit[index][1])
		total18 = front9 + back9
		data = item(date = date,
		h1 = roundSplit[0][1],
		h2 = roundSplit[1][1],
		h3 = roundSplit[2][1],
		h4 = roundSplit[3][1],
		h5 = roundSplit[4][1],
		h6 = roundSplit[5][1],
		h7 = roundSplit[6][1],
		h8 = roundSplit[7][1],
		h9 = roundSplit[8][1],
		h10 = roundSplit[9][1],
		h11= roundSplit[10][1],
		h12 = roundSplit[11][1],
		h13 = roundSplit[12][1],
		h14 = roundSplit[13][1],
		h15 = roundSplit[14][1],
		h16 = roundSplit[15][1],
		h17 = roundSplit[16][1],
		h18 = roundSplit[17][1],
		tee = tee,
		front = str(front9),
		back = str(back9),
		total = str(total18)

		)
		

		holeFoundList.append(data)


	data = {
		'name':name,
		'holes': holeFoundList
	}
	return render(request, 'show_holes.html', data)