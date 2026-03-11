# JES_101223101_tianjinhao_music.py
# Music Programs
# Course Name: Digital Signal Processing
# Music Name: A Little More Than Halfway
# Date: Spring 2026
# Author: TIAN Jinhao @ SUES
# 1 = G
# BPM = 82
# 6/8

#WARMUP BEFORE  .START()

from threading import Thread

import time

eighth = 366
two_bars = eighth * 12
one_bar = eighth * 6

def playNoteWrapper(note, duration, volume):
    playNote(note, duration, volume)

def playLeft():
    # Bar 1-2
    t1 = Thread(target=playNoteWrapper, args=(55, two_bars, 82))
    t2 = Thread(target=playNoteWrapper, args=(62, two_bars, 88))
    t1.start()
    t2.start()
    t1.join()
    t2.join()

    # Bar 3-4
    t3 = Thread(target=playNoteWrapper, args=(52, two_bars, 80))
    t4 = Thread(target=playNoteWrapper, args=(59, two_bars, 85))
    t5 = Thread(target=playNoteWrapper, args=(62, two_bars, 90))
    t3.start()
    t4.start()
    t5.start()
    t3.join()
    t4.join()
    t5.join()

    # Bar 5-6
    t6 = Thread(target=playNoteWrapper, args=(48, two_bars, 80))
    t7 = Thread(target=playNoteWrapper, args=(55, two_bars, 86))
    t8 = Thread(target=playNoteWrapper, args=(59, two_bars, 92))
    t6.start()
    t7.start()
    t8.start()
    t6.join()
    t7.join()
    t8.join()

    # Bar 7-8
    t9 = Thread(target=playNoteWrapper, args=(50, two_bars, 83))
    t10 = Thread(target=playNoteWrapper, args=(57, two_bars, 89))
    t11 = Thread(target=playNoteWrapper, args=(60, two_bars, 85))
    t9.start()
    t10.start()
    t11.start()
    t9.join()
    t10.join()
    t11.join()

    # Bar 9-10
    playNote(43, eighth, 88)
    playNote(50, eighth, 92)
    playNote(55, eighth, 95)
    playNote(59, eighth*2, 90)
    playNote(55, eighth, 92)

    playNote(43, eighth, 87)
    playNote(50, eighth, 91)
    playNote(55, eighth, 94)
    playNote(59, eighth*2, 89)
    playNote(55, eighth, 91)

    # Bar 11-12
    playNote(40, eighth, 88)
    playNote(47, eighth, 92)
    playNote(50, eighth, 95)
    playNote(55, eighth*2, 90)
    playNote(50, eighth, 92)

    playNote(40, eighth, 87)
    playNote(47, eighth, 91)
    playNote(50, eighth, 94)
    playNote(55, eighth*2, 89)
    playNote(50, eighth, 91)

    # Bar 13-14
    playNote(36, eighth, 88)
    playNote(43, eighth, 92)
    playNote(48, eighth, 95)
    playNote(52, eighth*2, 90)
    playNote(48, eighth, 92)

    playNote(36, eighth, 87)
    playNote(43, eighth, 91)
    playNote(48, eighth, 94)
    playNote(52, eighth*2, 89)
    playNote(48, eighth, 91)

    # Bar 15-16
    playNote(38, eighth, 88)
    playNote(45, eighth, 92)
    playNote(50, eighth, 95)
    playNote(54, eighth*2, 90)
    playNote(50, eighth, 92)

    playNote(38, eighth, 87)
    playNote(45, eighth, 91)
    playNote(50, eighth, 94)
    playNote(54, eighth*2, 89)
    playNote(50, eighth, 91)

    # Bar 17-18
    playNote(40, eighth, 89)
    playNote(47, eighth, 93)
    playNote(52, eighth, 96)
    playNote(56, eighth*2, 91)
    playNote(52, eighth, 93)

    playNote(40, eighth, 88)
    playNote(47, eighth, 92)
    playNote(52, eighth, 95)
    playNote(56, eighth*2, 90)
    playNote(52, eighth, 92)

    # Bar 19-20
    playNote(45, eighth, 90)
    playNote(52, eighth, 94)
    playNote(57, eighth, 97)
    playNote(60, eighth*2, 92)
    playNote(57, eighth, 94)

    playNote(45, eighth, 89)
    playNote(52, eighth, 93)
    playNote(57, eighth, 96)
    playNote(60, eighth*2, 91)
    playNote(57, eighth, 93)

    # Bar 21-22
    playNote(36, eighth, 90)
    playNote(43, eighth, 94)
    playNote(48, eighth, 97)
    playNote(52, eighth*2, 92)
    playNote(48, eighth, 94)

    playNote(36, eighth, 90)
    playNote(43, eighth, 94)
    playNote(48, eighth, 97)
    playNote(52, eighth*2, 92)
    playNote(48, eighth, 94)

    # Bar 23
    playNote(38, eighth, 90)
    playNote(45, eighth, 94)
    playNote(50, eighth, 97)
    playNote(54, eighth*2, 92)
    playNote(50, eighth, 94)

    # Bar 24
    t12 = Thread(target=playNoteWrapper, args=(38, one_bar, 100))
    t13 = Thread(target=playNoteWrapper, args=(45, one_bar, 90))
    t14 = Thread(target=playNoteWrapper, args=(50, one_bar, 85))
    t12.start()
    t13.start()
    t14.start()
    t12.join()
    t13.join()
    t14.join()

    # Bar 25-26
    playNote(43, eighth, 88)
    playNote(50, eighth, 92)
    playNote(55, eighth, 95)
    playNote(59, eighth, 90)
    playNote(55, eighth, 95)
    playNote(50, eighth, 92)

    playNote(43, eighth, 88)
    playNote(50, eighth, 92)
    playNote(55, eighth, 95)
    playNote(59, eighth, 90)
    playNote(55, eighth, 95)
    playNote(50, eighth, 92)

    # Bar 27
    t15 = Thread(target=playNoteWrapper, args=(69, eighth, 35))
    t16 = Thread(target=playNoteWrapper, args=(40, eighth, 90))
    t15.start()
    t16.start()
    t15.join()
    t16.join()

    t17 = Thread(target=playNoteWrapper, args=(69, eighth, 35))
    t18 = Thread(target=playNoteWrapper, args=(47, eighth, 90))
    t17.start()
    t18.start()
    t17.join()
    t18.join()

    t19 = Thread(target=playNoteWrapper, args=(69, eighth, 35))
    t20 = Thread(target=playNoteWrapper, args=(50, eighth, 90))
    t19.start()
    t20.start()
    t19.join()
    t20.join()

    t21 = Thread(target=playNoteWrapper, args=(69, eighth, 35))
    t22 = Thread(target=playNoteWrapper, args=(55, eighth, 90))
    t21.start()
    t22.start()
    t21.join()
    t22.join()

    t23 = Thread(target=playNoteWrapper, args=(69, eighth, 35))
    t24 = Thread(target=playNoteWrapper, args=(50, eighth, 90))
    t23.start()
    t24.start()
    t23.join()
    t24.join()

    t25 = Thread(target=playNoteWrapper, args=(69, eighth, 35))
    t26 = Thread(target=playNoteWrapper, args=(47, eighth, 90))
    t25.start()
    t26.start()
    t25.join()
    t26.join()

    # Bar 28
    playNote(40, eighth*3, 105)
    playNote(55, eighth*3, 95)

    # Bar 29-30
    playNote(36, eighth*3, 105)
    playNote(48, eighth*3, 95)

    playNote(36, eighth*3, 105)
    playNote(48, eighth*3, 95)

    # Bar 31-32
    playNote(38, eighth*3, 105)
    playNote(54, eighth*3, 95)

    playNote(38, eighth*3, 105)
    playNote(54, eighth*3, 95)

    # Bar 33-34
    playNote(43, eighth, 88)
    playNote(50, eighth, 92)
    playNote(55, eighth, 95)
    playNote(59, eighth, 90)
    playNote(55, eighth, 95)
    playNote(50, eighth, 92)

    playNote(43, eighth, 88)
    playNote(50, eighth, 92)
    playNote(55, eighth, 95)
    playNote(59, eighth, 90)
    playNote(55, eighth, 95)
    playNote(50, eighth, 92)

    # Bar 35-36
    playNote(40, eighth, 105)
    playNote(47, eighth, 95)
    playNote(50, eighth, 85)
    playNote(55, eighth, 95)
    playNote(50, eighth, 85)
    playNote(47, eighth, 95)

    playNote(40, eighth*3, 105)
    playNote(55, eighth, 85)
    playNote(50, eighth, 75)
    playNote(47, eighth, 85)

    # Bar 37-38
    playNote(36, eighth, 90)
    playNote(43, eighth, 94)
    playNote(48, eighth, 97)
    playNote(52, eighth, 92)
    playNote(48, eighth, 97)
    playNote(48, eighth, 94)

    playNote(36, eighth, 90)
    playNote(43, eighth, 94)
    playNote(48, eighth, 97)
    playNote(52, eighth, 92)
    playNote(48, eighth, 97)
    playNote(48, eighth, 94)

    # Bar 39
    playNote(38, eighth, 90)
    playNote(45, eighth, 94)
    playNote(50, eighth, 97)
    playNote(54, eighth, 92)
    playNote(50, eighth, 97)
    playNote(50, eighth+eighth/2, 94)

    # Bar 40
    t112 = Thread(target=playNoteWrapper, args=(38, two_bars, 95))
    t113 = Thread(target=playNoteWrapper, args=(45, two_bars, 85))
    t114 = Thread(target=playNoteWrapper, args=(50, two_bars, 75))
    t112.start()
    t113.start()
    t114.start()
    t112.join()
    t113.join()
    t114.join()

def playMiddle():
    # Bar 1-24
    playNote(0, one_bar*24, 0)

    # Bar 25-26
    playNote(74, eighth, 100)
    playNote(74, eighth, 100)
    playNote(74, eighth, 100)
    playNote(74, eighth, 100)
    playNote(74, eighth, 100)
    playNote(74, eighth, 100)

    playNote(74, eighth, 100)
    playNote(74, eighth, 100)
    playNote(74, eighth, 100)
    playNote(74, eighth, 100)
    playNote(74, eighth, 100)
    playNote(74, eighth, 100)

    # Bar 27
    playNote(74, eighth, 100)
    playNote(74, eighth, 100)
    playNote(74, eighth, 100)
    playNote(74, eighth, 100)
    playNote(69, eighth, 0)
    playNote(71, eighth, 0)

    # Bar 28
    playNote(76, eighth*3, 0)
    playNote(76, eighth, 0)
    playNote(76, eighth, 85)
    playNote(76, eighth, 0)

    # Bar 29-30
    playNote(76, eighth, 85)
    playNote(76, eighth, 85)
    playNote(76, eighth, 85)
    playNote(76, eighth, 85)
    playNote(76, eighth, 85)
    playNote(76, eighth, 85)

    playNote(76, eighth, 85)
    playNote(76, eighth, 85)
    playNote(76, eighth, 85)
    playNote(76, eighth, 85)
    playNote(76, eighth, 85)
    playNote(76, eighth, 85)

    # Bar 31
    playNote(74, eighth, 85)
    playNote(74, eighth, 85)
    playNote(74, eighth, 85)
    playNote(74, eighth, 85)
    playNote(72, eighth, 85)
    playNote(69, eighth, 85)

    # Bar 32
    t27 = Thread(target=playNoteWrapper, args=(69, eighth*3, 100))
    t28 = Thread(target=playNoteWrapper, args=(74, eighth*3, 90))
    t27.start()
    t28.start()
    t27.join()
    t28.join()

    t27 = Thread(target=playNoteWrapper, args=(66, eighth*3, 85))
    t28 = Thread(target=playNoteWrapper, args=(71, eighth*3, 75))
    t27.start()
    t28.start()
    t27.join()
    t28.join()

def playRight():
    # Bar1
    playNote(74, eighth, 122)
    playNote(69, eighth, 128)
    playNote(71, eighth, 125)
    playNote(74, eighth*2, 120)
    playNote(0, eighth, 0)

    # Bar2
    playNote(71, eighth, 123)
    playNote(78, eighth/2, 120)
    playNote(79, eighth/2, 126)
    playNote(78, eighth/2, 121)
    playNote(79, eighth/2, 127)
    playNote(78, eighth, 122)
    playNote(74, eighth, 129)
    playNote(69, eighth, 124)

    # Bar3
    playNote(74, eighth, 121)
    playNote(69, eighth, 127)
    playNote(71, eighth, 124)
    playNote(74, eighth*2, 129)
    playNote(0, eighth, 0)

    # Bar4
    playNote(71, eighth, 122)
    playNote(78, eighth/2, 129)
    playNote(79, eighth/2, 125)
    playNote(78, eighth/2, 120)
    playNote(79, eighth/2, 126)
    playNote(78, eighth, 121)
    playNote(74, eighth, 128)
    playNote(69, eighth, 123)

    # Bar5
    playNote(71, eighth, 123)
    playNote(64, eighth, 129)
    playNote(67, eighth, 126)
    playNote(76, eighth*2, 121)
    playNote(0, eighth, 0)

    # Bar6
    playNote(71, eighth, 124)
    playNote(76, eighth, 120)
    playNote(76, eighth, 126)
    playNote(76, eighth, 122)
    playNote(74, eighth, 128)
    playNote(71, eighth, 125)

    # Bar7
    playNote(74, eighth*2, 125)
    playNote(71, eighth, 121)
    playNote(71, eighth, 127)
    playNote(69, eighth, 123)
    playNote(67, eighth, 129)

    # Bar8
    playNote(69, eighth*2, 126)
    playNote(0, eighth, 0)
    playNote(0, eighth*2, 0)
    playNote(0, eighth, 0)

    # Bar9
    playNote(74, eighth, 112)
    playNote(69, eighth, 118)
    playNote(71, eighth, 115)
    playNote(74, eighth*2, 110)
    playNote(0, eighth, 0)

    # Bar10
    playNote(71, eighth, 113)
    playNote(78, eighth/2, 110)
    playNote(79, eighth/2, 116)
    playNote(78, eighth/2, 111)
    playNote(79, eighth/2, 117)
    playNote(78, eighth, 112)
    playNote(74, eighth, 119)
    playNote(69, eighth, 114)

    # Bar11
    playNote(74, eighth, 111)
    playNote(69, eighth, 117)
    playNote(71, eighth, 114)
    playNote(74, eighth*2, 109)
    playNote(0, eighth, 0)

    # Bar12
    playNote(71, eighth, 112)
    playNote(78, eighth/2, 109)
    playNote(79, eighth/2, 115)
    playNote(78, eighth/2, 110)
    playNote(79, eighth/2, 116)
    playNote(78, eighth, 111)
    playNote(74, eighth, 118)
    playNote(69, eighth, 113)

    # Bar13
    playNote(71, eighth, 113)
    playNote(64, eighth, 119)
    playNote(67, eighth, 116)
    playNote(76, eighth*2, 111)
    playNote(0, eighth, 0)

    # Bar14
    playNote(71, eighth, 114)
    playNote(76, eighth, 110)
    playNote(76, eighth, 116)
    playNote(76, eighth, 112)
    playNote(74, eighth, 118)
    playNote(71, eighth, 115)

    # Bar15
    playNote(74, eighth*2, 115)
    playNote(71, eighth, 111)
    playNote(71, eighth, 117)
    playNote(69, eighth, 113)
    playNote(67, eighth, 119)

    # Bar16
    playNote(69, eighth*2, 116)
    playNote(0, eighth, 0)
    playNote(0, eighth*2, 0)
    playNote(0, eighth, 0)

    # Bar17
    playNote(71, eighth, 113)
    playNote(70, eighth, 110)
    playNote(71, eighth, 116)
    playNote(71, eighth, 111)
    playNote(70, eighth, 117)
    playNote(71, eighth, 112)

    # Bar18
    playNote(71, eighth, 113)
    playNote(0, eighth, 0)
    playNote(76, eighth, 116)
    playNote(76, eighth*2, 111)
    playNote(71, eighth, 114)

    # Bar19
    playNote(74, eighth, 115)
    playNote(76, eighth, 111)
    playNote(76, eighth, 117)
    playNote(76, eighth, 113)
    playNote(74, eighth, 119)
    playNote(71, eighth, 115)

    # Bar20
    playNote(72, eighth*2, 116)
    playNote(0, eighth, 0)
    playNote(0, eighth*2, 0)
    playNote(71, eighth, 110)

    # Bar21
    playNote(74, eighth, 115)
    playNote(74, eighth, 111)
    playNote(74, eighth, 117)
    playNote(74, eighth, 113)
    playNote(79, eighth, 119)
    playNote(76, eighth, 115)

    # Bar22
    playNote(74, eighth, 115)
    playNote(74, eighth+eighth/2, 111)
    playNote(74, eighth/2, 117)
    playNote(74, eighth, 119)
    playNote(79, eighth, 115)
    playNote(81, eighth*2, 115)

    # Bar 23
    playNote(78, eighth*2, 116)
    playNote(0, eighth, 0)
    playNote(0, eighth*2, 0)

    # Bar 24
    playNote(0, eighth*3, 0)
    playNote(74, eighth, 120)
    playNote(76, eighth, 120)
    playNote(74, eighth, 120)

    # Bar 25-26
    playNote(79, eighth, 120)
    playNote(81, eighth, 120)
    playNote(78, eighth, 120)
    playNote(79, eighth, 120)
    playNote(81, eighth, 120)
    playNote(78, eighth, 120)

    playNote(79, eighth, 120)
    playNote(81, eighth, 120)
    playNote(78, eighth, 120)
    playNote(79, eighth, 120)
    playNote(81, eighth, 120)
    playNote(78, eighth, 120)

    # Bar 27
    playNote(79, eighth, 120)
    playNote(79, eighth, 120)
    playNote(79, eighth, 120)
    playNote(79, eighth, 120)
    playNote(74, eighth, 120)
    playNote(76, eighth, 120)

    # Bar 28
    playNote(76, eighth*2, 120)
    playNote(0, eighth, 0)
    playNote(76, eighth, 120)
    playNote(79, eighth, 120)
    playNote(76, eighth, 120)

    # Bar 29
    playNote(83, eighth, 140)
    playNote(82, eighth, 140)
    playNote(83, eighth, 140)
    playNote(83, eighth, 140)
    playNote(82, eighth, 140)
    playNote(83, eighth, 140)

    # Bar 30
    playNote(83, eighth, 140)
    playNote(82, eighth, 140)
    playNote(83, eighth, 140)
    playNote(83, eighth, 140)
    playNote(76, eighth, 140)
    playNote(79, eighth, 140)

    # Bar 31
    playNote(78, eighth, 140)
    playNote(78, eighth, 140)
    playNote(78, eighth, 140)
    playNote(78, eighth, 140)
    playNote(76, eighth, 140)
    playNote(74, eighth, 140)

    # Bar 32
    playNote(74, eighth+eighth/2, 105)
    playNote(71, eighth+eighth/2, 0)
    playNote(71, eighth, 120)
    playNote(72, eighth, 120)
    playNote(74, eighth, 120)

    # Bar 33-34
    playNote(79, eighth, 120)
    playNote(81, eighth, 120)
    playNote(78, eighth, 120)
    playNote(79, eighth, 120)
    playNote(81, eighth, 120)
    playNote(78, eighth, 120)

    playNote(79, eighth, 120)
    playNote(81, eighth, 120)
    playNote(78, eighth, 120)
    playNote(79, eighth, 120)
    playNote(81, eighth, 120)
    playNote(78, eighth, 120)

    # Bar 35
    playNote(79, eighth, 120)
    playNote(79, eighth, 120)
    playNote(79, eighth, 120)
    playNote(79, eighth, 120)
    playNote(74, eighth, 120)
    playNote(76, eighth, 120)

    # Bar 36
    playNote(76, eighth*2, 120)
    playNote(0, eighth, 0)
    playNote(76, eighth, 120)
    playNote(79, eighth, 120)
    playNote(76, eighth, 120)

    # Bar 37
    playNote(83, eighth, 120)
    playNote(82, eighth, 120)
    playNote(83, eighth, 120)
    playNote(83, eighth, 120)
    playNote(82, eighth, 120)
    playNote(83, eighth, 120)

    # Bar 38
    playNote(83, eighth, 120)
    playNote(82, eighth, 120)
    playNote(83, eighth, 120)
    playNote(83, eighth, 120)
    playNote(76, eighth, 120)
    playNote(79, eighth, 120)

    # Bar 39
    playNote(78, eighth, 120)
    playNote(78, eighth, 120)
    playNote(78, eighth, 120)
    playNote(78, eighth, 120)
    playNote(76, eighth, 120)
    playNote(74, eighth, 120)

    # Bar 40
    playNote(76, eighth/2, 75)
    playNote(74, eighth*2+eighth/2, 105)
    playNote(71, eighth, 0)
    playNote(74, eighth*2, 120)

    # Bar 41
    playNote(71, eighth, 105)
    playNote(71, eighth*5, 115)

    # Bar 42
    playNote(0, one_bar, 0)

# main
def audio_warmup():
    playNote(0, 2000, 0)
    playNote(0, 50, 0)
    time.sleep(1)

audio_warmup()

t_right = Thread(target=playRight)
t_middle = Thread(target=playMiddle)
t_left = Thread(target=playLeft)

t_left.start()
t_middle.start()
t_right.start()

t_left.join()
t_middle.join()
t_right.join()