import json
import math
import os
import tempfile
import zlib
from pathlib import Path

PROGRAM_DIR = Path(__file__).resolve().parent / "setting"
LIMIT_KEYS = ("mink", "maxk", "vmin", "vmax")


def read_last_program():
    try:
        slot = int((PROGRAM_DIR / "last_program.txt").read_text(encoding="utf-8-sig").strip())
    except (OSError, ValueError):
        return 1
    return slot if 1 <= slot <= 10 else 1


def save_last_program(slot):
    PROGRAM_DIR.mkdir(parents=True, exist_ok=True)
    tmp = tempfile.NamedTemporaryFile(mode="w", encoding="ascii", dir=PROGRAM_DIR, delete=False)
    try:
        with tmp:
            tmp.write(str(slot))
        os.replace(tmp.name, PROGRAM_DIR / "last_program.txt")
    finally:
        if os.path.exists(tmp.name):
            os.unlink(tmp.name)


def program_path(slot):
    return PROGRAM_DIR / f"program_{slot:02d}.txt"


def program_check(data):
    raw = json.dumps(data, ensure_ascii=False, sort_keys=True, allow_nan=False,
                     separators=(",", ":")).encode("utf-8")
    return zlib.crc32(raw)


def validate_program(data, slot):
    if (not isinstance(data, dict) or data.get("version") != 1
            or data.get("program_index") != slot):
        raise ValueError("Wrong program number or version.")
    name = data.get("program_name")
    if not isinstance(name, str) or not name.strip() or len(name) > 30:
        raise ValueError("Enter a program name (1–30 characters).")
    limits = data.get("settings")
    if not isinstance(limits, dict) or any(
            type(limits.get(k)) not in (int, float) or not math.isfinite(limits[k])
            for k in LIMIT_KEYS):
        raise ValueError("Enter four finite numeric limits.")
    if limits["mink"] >= limits["maxk"] or limits["vmin"] >= limits["vmax"]:
        raise ValueError("Kmin must be below Kmax and Vmin below Vmax.")


def read_program(slot):
    try:
        text = program_path(slot).read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        return None
    data = json.loads(text)
    validate_program(data, slot)
    if data.pop("check_value", None) != program_check(data):
        raise ValueError("Program checksum mismatch.")
    return data


def write_program(slot, name, limits):
    data = dict(version=1, program_index=slot, program_name=name.strip(), settings=limits)
    validate_program(data, slot)
    data["check_value"] = program_check(data)
    PROGRAM_DIR.mkdir(parents=True, exist_ok=True)
    tmp = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=PROGRAM_DIR, delete=False)
    try:
        with tmp:
            json.dump(data, tmp, ensure_ascii=False, indent=2, allow_nan=False)
        os.replace(tmp.name, program_path(slot))
    finally:
        if os.path.exists(tmp.name):
            os.unlink(tmp.name)


from PyQt5 import QtCore, QtGui, QtWidgets
########################################################33
import matplotlib.pyplot as plotter
from pyqtgraph import PlotWidget, plot
from PyQt5.QtGui import QColor, QPainter, QPolygon, QBrush, QPolygonF, QFont, QPen
import time
from random import randint
from PyQt5.QtWidgets import QApplication, QMainWindow, QGraphicsScene, QGraphicsView, \
    QGraphicsItem, QGraphicsTextItem, QGraphicsRectItem, QWidget, QHBoxLayout, QFrame, QScrollArea, QTabWidget, \
    QVBoxLayout, QLabel

import pyqtgraph as pg
from PyQt5 import Qt
from PyQt5.QtGui import QPixmap
import numpy as np
import sys  # We need sys so that we can pass argv to QApplication
import os
from PyQt5.QtCore import QPointF
import math
import cmath
from collections import deque
import threading as thread
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from scipy.stats import circmean
from math import pi
from PyQt5.QtWidgets import QMessageBox
from PyQt5.QtWidgets import QApplication, QWidget, QInputDialog, QLineEdit, QFileDialog, QDialog, QVBoxLayout
from PyQt5.QtGui import QIcon
from openpyxl import Workbook
from openpyxl.worksheet.header_footer import HeaderFooter

#####pdf libs
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
import numpy as np
import matplotlib.pyplot as plt
from reportlab.lib import colors
import matplotlib
import datetime
from scipy.signal import butter, filtfilt
import math

cn1 = 0;
from scipy.stats import circmean
from scipy import signal
from math import pi
import sys
##################################################################################3
single_test=1


##################
packat_num=4096
adc_state=0
num_ch=8  ## 16bit chanal number
rec_8bit_len = 8192 * 4
rec_u16buff = 20 * rec_8bit_len * [0]
rec_u16buffch2 = 20 * rec_8bit_len * [0]
rec_u16buffch3 = 20 * rec_8bit_len * [0]
samplingtime = 5
fsampling = 10
# The first idle poll must advertise the acquisition length before the GUI is online.
total_packByte = max(1, int(samplingtime * 1000 * fsampling / (rec_8bit_len / (num_ch * 2))))
samplingFrequency = fsampling * 1000
vib_cutoff_freq_filter=100
motor_state=0
y_state=0
packat_data1 = 0
################################################################################
###############define

# fft_finish=1

##########################

deg2rad = 0.0174532
inport = 27
Rpispi = 0
vrms = 0
irms = 0
PF = 0
Power_three_phase = 0


def rmsValue(arr, n):
    square = 0
    mean = 0.0
    root = 0.0
    if n > 0 and len(arr) > 0:
        # Calculate square
        for i in range(0, n):
            square += (arr[i] ** 2)

        # Calculate Mean
        mean = (square / (float)(n))

        # Calculate Root
        root = math.sqrt(mean)

    return root


# Rpispi_int()
# #Rpigpio_int()
rotor_d_ok=10
rotor_Eccentric =10
testPower=48
speed_lower_bound=2400
speed_upper_bound=2700
scaling_sample_ratee=30000
scaling_time_durationn=3
costiron_den = 7
cailb1amp_paraddr = 0
cailb1deg_paraddr = 1
cailb2amp_paraddr = 2
cailb2deg_paraddr = 3
cailb2pos_paraddr = 4
cailb2trial_paraddr = 5
cailbspeed_paraddr = 6
dsize_paraddr = 7
Drilling_dia_paraddr = 8
mass_dia_paraddr = 9
diagram_refresh_int = 0
parametr = []
help_file = "POWER.jpg"
Trialmass_value = 0

fin = 1
c1 = 0

in_data = np.arange(0, 1200, 1)
in_data2 = np.arange(0, 1200, 1)
for r in range(1200):
    in_data[r] = 0
    in_data2[r] = 0

# Device is the chip select pin. Set to 0 or 1, depending on the connections
input = []
send2_size = 400
spi_send2 = send2_size * [1];
spi_rec = 2200 * [0];
spi_rec2 = 2200 * [0];
watch_dog = 0
watch_dog_count = 0
receive_size = 200
send_size = 200
receive_buff = receive_size * [1]
send_buff = send_size * [1]
rec_buff = send_size * [1]
com_char = str(send_size * ['AAAA'])
# print(com_char[1:20])
for i in range(receive_size - 1):
    receive_buff[i] = 1
for i in range(send_size):
    send_buff[i] = 5
y_rms_mean = 0
degbuff_mean = 0
speed_shaft = 0
pos_shaft = 0
deg = 0
t_vect_tet_out = 0
fulldeg_sample_mean = 0
dequ_maxsample = 50
sampl_countdis = 0
degbuff_sample = deque(maxlen=dequ_maxsample)
fulldeg_sample = deque(maxlen=dequ_maxsample)

conection_er2 = 0
adcpack_size = 1920

#######


adc_sel = 0
max_samlepack_pre = 0
########
#testPower= 0

max_samlepack = round(samplingtime * samplingFrequency / adcpack_size)
# max_samlepack = 200
psamling_cnt = max_samlepack
amplitude10=[]
rec_buffmainadc1 = []
rec_buffmainadc2 = [0]
rec_buffmainadc3 = [0]
rec_buffmainadc4 = [0]
rec_buffmainadc5 = [0]
rec_buffmainadc6 = [0]
rows, cols = (2500, 1)
rec_buffmainadc7 = [0]

rec_buffmainadc8 = [0]
rec_buffmainpulse = [0]
rec_buffmain2 = [0, 0]
rec_buffmain3 = [0, 0]
rec_buffmainch2 = [0, 0]
pre_samplingtime = 0
phaseAstat_cnt = 0
sample_reset = 0
test_sample_cnt = 0
smple_testen = 0
rec_buffmainadc12 = [0]
rec_buffmainadc22 = [0]
rec_buffmainadc32 = [0]
rec_buffmainadc42 = [0]
rec_buffmainadc52 = [0]
rec_buffmainadc62 = [0]
rec_buffmainadc72 = [0]
rec_buffmainadc82 = [0]
rec_buffmainadc83 = [0]
rec_buffmainpulse2 = [0]
data_analys_start = 0
decibel = 0
savebuff_loc = 'savebuff.TXT'
read_filestate = 0
raspi_offen = 0

v1_gain = 0.0205
v2_gain = 0.0205
v3_gain = 0.0205
I1_gain = 0.008485
I2_gain = 0.008485
I3_gain = 0.008485
dc_v_gain = 0.01344
dc_I_gain = 0.0091239

hmi_add = 10
pwm_set = 0
modbus_By_cnt = 3
modbus_slave_add = hmi_add
hmi_state = 2


def crc_calc(buffers, buf_size):
    bycoun = buf_size;
    CRC6 = 0xffff;
    CRC2 = 0;
    data = 0;
    datach = 0;
    scan = 0;
    scan = 0;
    scan2 = 0;
    while scan2 < bycoun:
        data = data ^ buffers[scan2]
        if scan2 == 0:
            data = CRC6 ^ buffers[0]
        scan = 0
        while scan < 8:
            datach = data & 0x0001
            data = data >> 1
            if datach > 0:
                data = 0xA001 ^ data
            scan += 1
        scan2 += 1
    return data


####################################################################
def crc2_calc(buffers, buf_size):
    w_out = 0
    scanw = 0
    buffer = 0
    scanwen = 0
    data = 0;
    while scanw < buf_size:

        for s in range(2):
            if (s == 1):
                buffer = (buffers[scanw] >> 8)
            if (s == 0):
                buffer = (buffers[scanw] & 0x00ff)
            CRC6 = 0xffff;
            CRC2 = 0;
            datach = 0;
            scan = 0;
            scan = 0;
            scan2 = 0;

            data = data ^ buffer
            if scanwen == 0:
                data = CRC6 ^ buffer
                scanwen = 1
            scan = 0
            while scan < 8:
                datach = data & 0x0001
                data = data >> 1
                if datach > 0:
                    data = 0xA001 ^ data
                scan += 1

        scanw = scanw + 1
    return data


matplotlib.use('agg')

pass_status = "please enter password first"
pass_correct = 1
pass2_correct=2
x_state = 20 * [0]
ystate = 24 * [0]
win_x = 1600
win_y = 900
cn1 = 0;

progress_width = 40
progress_height = 400

motorserialnum_width = 200
motorserialnum_height = 30

V_A_button_x = 90
V_A_button_y = 450

Rotor_inspection_button_y = 500

setting_button_x = 100
setting_button_y = 860

setting2_button_x=250
saveas_button_x = 400
password_button_x = 550




button_width = 140
button_height_s = 25
button_height_m = 30
button_height_b = 40

label_dis_x = 100
label_dis_x2 = 400
label_dis_y = 500
y_dis_L =40
#####
# tab2
label_dis_xt2 = 50
label_dis_yt2 = 100
label_dis2_xt2 = 500
label_spin_dis = 300
label_spin_dis2 = 380
radio_dis = 30

label_widtht2 = 250
label_widtht22 = 350
#####
#tab3
label_dis_xt3 = 50
label_dis_yt3 = 100

password_button_xt3=250
###########
# tab4
label_dis_yt4 = 80
label_dis_xt4 = 10
label2_dis_xt4 = 110
label3_dis_xt4 = 210
#########


label_width = 120
label_width2 = 200
label_widtht3 = 50
label_heightt3 = 30
label_height = 40

dspinbox_dis_x = 230
dspinbox_dis_x2 = 610

# tab4
dspinbox_dis_xt4 = 80
dspinbox2_dis_xt4 = 180
dspinbox3_dis_xt4 = 280
spinbox_width = 150
spinbox_widtht3 = 50
spinbox_heightt4 = 28
spinbox_height = 28
spboxMaximum = 99999999
Motor_num = "Not Named"
user_name = "Not Named"
status = "unknown"
Voltage1 = 380
Voltage2 = 400
Voltage3 = 450
Iph1 = 10
Iph2 = 20
Iph3 = 30
Power = 0
P_F = 0
V_Thd = 0
I_Thd = 0
Rotor = 0
Temp = 25
Sound_Level = 0
pc_date = 1
receive_finish = 0
refresh_diag = 0
psamling_cnt_pre = 0
decibel = 0

progressbar_style = ("""QProgressBar{
                color : black;
                font-size:15px;
                writing-mode:vertical-rl;

            }""")
progressbar_label_style = ("""QLabel{
                color : black;
                font-size:15px;

            }""")
listWidgetcss = ("""QListWidget{
                color : black;
                background-color: '#D7DBDC';
                font-size:19px;
            }""")
label_scrollcss = ("""QLabel{
                color : black;
                font-size:19px;
            }""")
lineeditcss = ("""QLineEdit{
                color : black;
                background-color: '#D7DBDC';
                font-size:12px;
            }""")
buttoncss_S = ("""QPushButton{
                color : black;
                background-color: #A9CCE3 ;
                border-radius: 5px;
                font-size:12px;
            }""" + """QPushButton:hover{
                background-color: rgb(120,224,235);
            }""")

buttoncss_B = ("""QPushButton{
                color : black;
                border-radius: 5px;
                font-size:15px;
                background-color: #A9CCE3;

            }""" + """QPushButton:hover{
                background-color: rgb(120,224,235);
            }""")

labelcss = ("""QLabel{
                color : black;
                background-color: '#F6F7F2';
                font-size:19px;
            }""")

doublespinboxcss = ("""QDoubleSpinBox {
                color : black;
                background-color: '#F6F7F2';
                font-size:19px;
                border: 0
            }""")
texteditcss = ("""QTextEdit {
                color : black;
                background-color: '#D7DBDC';
                font-size:19px;
                border: 0
            }""")


# Set the position and size of the chart image

########################################################3
def thread1():
    while (True):
        class Ui_MainWindow(QWidget):
            global winx_pro, winy_pro, win_x, win_y, Motor_num, user_name, listWidget, spi3_rec, x_state, cn1, receive_finish
            global ystate, receive_finish, adc_sel, refresh_diag, max_samlepack,y_state
            global raspi_offen

            def __init__(self):
                self.buz_cnt=0
                self.min_pow = 0
                self.max_pow = 0
                self.P_min_220=0
                self.mean_curr_dc=0
                ############
                self.test_mstate = 12
                self.next_mstate = 0
                self.delay_cnt = 0
                self.delay_state = 1
                self.k3_close = 2
                self.k3_close_b = 3
                self.k3_close_c = 4
                self.k3_stop = 5
                self.stop_mstate = 6
                self.k3_close_d=7
                self.k2_close=8
                self.k1_close=9
                self.k1_close_b=10
                self.k1_close_c=11
                self.k1_stop=12
                self.k1_stop_b=13
                ###########
                self.y_statelist=8*[0]
                self.y_state_timer=0
                self.sen_gain=1.526e-4
                self.volt_gain = 0.01161111
                self.curr_gain=1.353e-4*1.9
                self.adc_state=0
                self.start_delay=0
                self.pre_test_mode=5
                self.test_mode = 0
                self.alarm_total_sum=0
                self.input_state=0
                self.pre_input_state=0
                self.good_cnt=0
                try:
                    with open("cer.txt", "r") as f:
                        self.good_cnt = int(f.read().strip())
                except:
                    self.good_cnt = 0  # اگر فایل نبود یا خراب بود
                super().__init__()


            def setupUi(self, MainWindow):
                global receive_finish, refresh_diag, max_samlepack

                MainWindow.setObjectName("MainWindow")

                ####our screen size
                self.screen = app.primaryScreen()
                size = self.screen.size()
                # print( (size.width(), size.height()))
                #### find window size
                self.win_sizex = int(size.width() / 1)
                self.win_sizey = int(size.height() / 1)

                self.winx = self.win_sizex / 200
                self.winy = self.win_sizey / 200

                self.winx_pro = (self.win_sizex / win_x)
                self.winy_pro = (self.win_sizey / win_y)
                self.winx1 = self.winx_pro
                self.winy1 = self.winy_pro

                #### background color
                self.tabbackcolor = '#F6F7F2'#'#D7DBDC'  # '#001618;'

                self.tab_bacolor = 'background-color:' + self.tabbackcolor

                #### creat tab and add to mainwindow

                MainWindow.resize(self.win_sizex, self.win_sizey)
                self.centralwidget = QtWidgets.QWidget(MainWindow)
                self.centralwidget.setObjectName("centralwidget")

                self.tabWidget = QtWidgets.QTabWidget(self.centralwidget)
                self.tabWidget.setGeometry(QtCore.QRect(0, -100, self.win_sizex, self.win_sizey + 200))
                self.tabWidget.setStyleSheet(self.tab_bacolor)
                self.tabWidget.setObjectName("tabWidget")
                ####tab1
                self.tab1_int()
                self.tabWidget.addTab(self.tab1, "")

                ####tab2
                self.tab2_int()
                self.tabWidget.addTab(self.tab2, "")



                ##################################

                MainWindow.setCentralWidget(self.centralwidget)

                self.retranslateUi(MainWindow)
                QtCore.QMetaObject.connectSlotsByName(MainWindow)

                ##################################################################3
                #############################################################################################3
                self.three_Linevolt = 1
                self.three_Linecurrent = 2
                self.FFT_voltage = 3
                self.FFT_current = 4
                self.threecurrent_click()
                self.dc_v = 0
                self.dc_I = 0
                self.dcv_ok_cnt = 0
                self.dc_I_len = 0
                self.user_samplingtime = samplingtime
                self.dc_I_pri = 0

                self.graph1_displaymode = self.three_Linecurrent
                self.Rotor_inspection_int = 0




                self.dc_v_per = 0
                self.dc_v_percnt = 0
                #############################################################################################3
                self.fft_displaymode=0
                #pass_correct = 1:
                #####################################################################
                self.timer = QtCore.QTimer()
                self.timer.setInterval(100)
                self.seen_link_epoch = 0
                self.sync_input = True
                self.dismissed_link_epoch = None
                self.link_banner = QtWidgets.QFrame(self.centralwidget)
                self.link_banner.setObjectName("connectionBanner")
                self.link_banner.setStyleSheet(
                    "#connectionBanner {background-color: #b51426; border-radius: 16px;}"
                    "#connectionBanner QLabel {color: white; background: transparent;"
                    "font: bold 32px Tahoma;}"
                    "#connectionBanner QPushButton {background: white; color: #971121;"
                    "font: bold 16pt Tahoma; padding: 6px 26px; border-radius: 6px;}")
                link_layout = QtWidgets.QVBoxLayout(self.link_banner)
                link_layout.setContentsMargins(40, 24, 40, 24)
                link_layout.setSpacing(16)
                self.link_title = QtWidgets.QLabel()
                self.link_title.setAlignment(QtCore.Qt.AlignCenter)
                link_layout.addWidget(self.link_title)
                link_cancel = QtWidgets.QPushButton("Cancel")
                link_cancel.clicked.connect(self.dismiss_connection_error)
                link_layout.addWidget(link_cancel, 0, QtCore.Qt.AlignCenter)
                self.link_banner.hide()
                self.timer.timeout.connect(self.update)
                self.timer.start()

                ###########################################################################3

            def tab1_int(self):
                global Motor_num, user_name, listWidget, spi3_rec, penl10, penl11, penl12, max_samlepack

                self.tab1 = QtWidgets.QWidget()
                self.tab1.setObjectName("tab1")
                penl1 = pg.mkPen('#580000')
                penl1.setWidth(2)
                penl2 = pg.mkPen('#0effb4')
                penl2.setWidth(1)
                penl3 = pg.mkPen('#ef1331')
                penl3.setWidth(1)
                ###error area

                ###############

                #### Graph1 #############################################
                self.first_graphicsView = PlotWidget(self.tab1)
                self.first_graphicsView.getViewBox().setMouseMode(pg.ViewBox.RectMode)
                self.first_graphicsView.setGeometry(
                    QtCore.QRect(int((self.win_sizex / win_x) * 50), int((self.win_sizex / win_x) * 130),
                                 int((self.win_sizex / win_x) * 1400), int((self.win_sizex / win_x) * 300)))
                self.first_graphicsView.setObjectName("graphicsView")
                self.first_graphicsView.setBackground(self.tabbackcolor)
                self.data_line = self.first_graphicsView.plot(pen=penl1)
                self.first_graphicsView.setYRange(-100, 0)
                self.first_graphicsView.setXRange(0, 250)
                self.first_graphicsView.getAxis('bottom').setPen('black')
                self.first_graphicsView.getAxis('bottom').setTextPen('black')
                self.first_graphicsView.getAxis('left').setPen('black')
                self.first_graphicsView.getAxis('left').setTextPen('black')
                #### Graph2 #######################################
                self.second_graphicsView = PlotWidget(self.tab1)
                self.second_graphicsView.getViewBox().setMouseMode(pg.ViewBox.RectMode)
                self.second_graphicsView.setGeometry(QtCore.QRect(int(self.winx_pro * 800), int(self.winy_pro * 500),
                                                                  int(self.winx_pro * 700), int(self.winy_pro * 300)))
                self.second_graphicsView.setObjectName("graphicsView")
                self.second_graphicsView.setBackground(self.tabbackcolor)
                self.data_line2 = self.second_graphicsView.plot(pen=penl2)
                self.second_graphicsView.setYRange(-100, 0)
                self.second_graphicsView.setXRange(0, 250)
                self.second_graphicsView.getAxis('bottom').setPen('black')
                self.second_graphicsView.getAxis('bottom').setTextPen('black')
                self.second_graphicsView.getAxis('left').setPen('black')
                self.second_graphicsView.getAxis('left').setTextPen('black')
                ############
                #### Graph3 #######################################
                self.ThirdـgraphicsView = PlotWidget(self.tab1)
                self.ThirdـgraphicsView.getViewBox().setMouseMode(pg.ViewBox.RectMode)
                self.ThirdـgraphicsView.setGeometry(QtCore.QRect(int(self.winx_pro * 50), int(self.winy_pro * 500),
                                                                  int(self.winx_pro * 700), int(self.winy_pro * 300)))
                self.ThirdـgraphicsView.setObjectName("graphicsView")
                self.ThirdـgraphicsView.setBackground(self.tabbackcolor)
               # self.data_line2 = self.ThirdـgraphicsView.plot(pen=penl2)
                self.ThirdـgraphicsView.setYRange(0, 30000)
                #self.ThirdـgraphicsView.setXRange(0, 250)
                self.ThirdـgraphicsView.getAxis('bottom').setPen('black')
                self.ThirdـgraphicsView.getAxis('bottom').setTextPen('black')
                self.ThirdـgraphicsView.getAxis('left').setPen('black')
                self.ThirdـgraphicsView.getAxis('left').setTextPen('black')

                penl10 = pg.mkPen('#e97451')
                penl10.setWidth(2)
                penl11 = pg.mkPen('#a57c48')
                penl11.setWidth(1)
                penl12 = pg.mkPen('#ff5b5b')
                penl12.setWidth(1)
                penl122 = pg.mkPen('#55aaff')
                penl122.setWidth(1)
                penl13 = pg.mkPen('#0000d0')
                penl13.setWidth(1)
                penl14 = pg.mkPen('#ff0081')
                penl14.setWidth(1)
                penl15 = pg.mkPen('#ffb395')
                penl15.setWidth(1)
                penl16 = pg.mkPen('#00b50b')
                # penl16 =setWidth(1)
                penl17 = pg.mkPen('#f9ce1d')
                self.data_linew10 = self.first_graphicsView.plot(pen=penl10)
                self.data_linew11 = self.first_graphicsView.plot(pen=penl11)
                self.data_linew12 = self.first_graphicsView.plot(pen=penl12)
                self.data_linew122 = self.first_graphicsView.plot(pen=penl122)
                self.data_linew13 = self.second_graphicsView.plot(pen=penl10)
                self.data_linew14 = self.second_graphicsView.plot(pen=penl11)
                self.data_linew15 = self.second_graphicsView.plot()
                self.data_linew16 = self.ThirdـgraphicsView.plot(pen=penl11)
                self.data_linew17 = pg.InfiniteLine(angle=0, movable=False, pen=penl12)
                self.data_linew18 = pg.InfiniteLine(angle=0, movable=False, pen=penl13)
                for line in (self.data_linew17, self.data_linew18):
                    self.ThirdـgraphicsView.addItem(line, ignoreBounds=True)
                    line.hide()
                self.data_linew19 = self.second_graphicsView.plot()
                self.data_linew20 = self.second_graphicsView.plot()
                #self.data_linew14 = self.third_graphicsView.plot(pen=penl11)
                #self.data_linew15 = self.second_graphicsView.plot(pen=penl15)
                # self.data_linew16 = self.wave_graphicsView.plot(pen=penl16)
                # self.data_linew17 = self.wave_graphicsView.plot(pen=penl17)

                # self.data_linew2 = self.wave_graphicsView.plot(pen=penl3)
                ######progress Bar
                self.Progressbar_label = QtWidgets.QLabel(self.tab1)
                self.Progressbar_label.setStyleSheet(labelcss)
                self.Progressbar_label.setGeometry(
                    QtCore.QRect(int(self.winx_pro * 850), int(self.winy_pro * 800),
                                 int(self.winx_pro * label_width), int(self.winy_pro * label_height)))
                self.Progressbar_label.setStyleSheet(progressbar_label_style)
                self.Progressbar_label.setText("initial")
                self.Progressbar_label.setHidden(True)

                self.Progressbar_label.setAlignment(QtCore.Qt.AlignRight)
                self.Progressbar = QtWidgets.QProgressBar(self.tab1)
                self.Progressbar.setGeometry(QtCore.QRect(int(self.winx_pro * (1000)),
                                                          int(self.winy_pro * setting_button_y),
                                                          int(self.winx_pro * progress_height),
                                                          int(self.winy_pro *progress_width )))
                self.Progressbar.setOrientation(Qt.Horizontal)  ############
                self.Progressbar.setMinimum(int(0))
                self.Progressbar.setMaximum(int(310))
                self.Progressbar.setValue(0)
                # self.Progressbar_label.setText(f'initial{0}%')

                # progress_value=self.Progressbar.value()
                # self.Progressbar_label.setText(f'initial{progress_value}%')
                # self.Progressbar.setFormat("initial:%p%")

                ###1
                self.pushButton_setting = QtWidgets.QPushButton(self.tab1)
                self.pushButton_setting.setGeometry(
                    QtCore.QRect(int(self.winx_pro * 1450), int(self.winy_pro * setting_button_y),
                                 int(self.winx_pro * button_width), int(self.winy_pro * button_height_b)))
                self.pushButton_setting.setObjectName("pushButton1")
                self.pushButton_setting.setText("setting")
                self.pushButton_setting.setStyleSheet(buttoncss_B)
                self.pushButton_setting.clicked.connect(self.set1_click)
                self.settings_button = self.pushButton_setting
                ###2
                #######################
                self.label_time = QtWidgets.QLabel(self.tab1)
                self.label_time.setStyleSheet(labelcss)
                self.label_time.setGeometry(
                    QtCore.QRect(int(self.winx_pro * dspinbox_dis_x*1.1), int(self.winy_pro * setting_button_y*1.005),
                                 int(self.winx_pro * label_width2), int(self.winy_pro * label_height)))
                self.label_time.setText("samplingtime sec:")
                self.label_time.setHidden(False)
                self.label_time.setAlignment(QtCore.Qt.AlignRight)
                ####PushButton###################################
                self.status_lbl = QLabel("STOP", self.tab1)
                self.status_lbl.setAlignment(Qt.AlignCenter)
                self.status_lbl.setGeometry(
                    QtCore.QRect(int(self.winx_pro * setting_button_x), int(self.winy_pro * setting_button_y-50),
                                 int(self.winx_pro * button_width), int(self.winy_pro * button_height_b-10)))
                self.status_lbl.setStyleSheet("background-color: red; color: white; font-weight: bold;")
                ###1
                self.status_2lbl = QLabel(" ", self.tab1)
                self.status_2lbl.setAlignment(Qt.AlignCenter)
                self.status_2lbl.setGeometry(
                    QtCore.QRect(int(self.winx_pro * setting_button_x*7.5), int(self.winy_pro * setting_button_y - 50),
                                 int(self.winx_pro * button_width), int(self.winy_pro * button_height_b - 10)))
                self.status_2lbl.setStyleSheet("background-color: white; color: white; font-weight: bold;")
                #####
                self.pushButton_setting = QtWidgets.QPushButton(self.tab1)
                self.pushButton_setting.setGeometry(
                    QtCore.QRect(int(self.winx_pro * setting_button_x), int(self.winy_pro * setting_button_y),
                                 int(self.winx_pro * button_width), int(self.winy_pro * button_height_b)))
                self.pushButton_setting.setObjectName("pushButton1")
                self.pushButton_setting.setText("start")
                self.pushButton_setting.setStyleSheet(buttoncss_B)
                self.pushButton_setting.clicked.connect(self.startclick)
                ###2
                ###1
                self.pushButton_FFT = QtWidgets.QPushButton(self.tab1)
                self.pushButton_FFT .setGeometry(
                    QtCore.QRect(int(self.winx_pro * setting_button_x*6), int(self.winy_pro * setting_button_y),
                                 int(self.winx_pro * button_width), int(self.winy_pro * button_height_b)))
                self.pushButton_FFT .setObjectName("pushButton2")
                self.pushButton_FFT .setText("FFT")
                self.pushButton_FFT .setStyleSheet(buttoncss_B)
                self.pushButton_FFT .clicked.connect(self.fft_click)
                if single_test == 1:
                    self.pushButton_FFT.setEnabled(False)
                    viewport = self.second_graphicsView.viewport()
                    self.fft_notice = QtWidgets.QFrame(viewport)
                    self.fft_notice.setObjectName("fftNotice")
                    self.fft_notice.setAttribute(QtCore.Qt.WA_TransparentForMouseEvents)
                    self.fft_notice.setStyleSheet(
                        "#fftNotice {background: #eef7ff; border: 2px solid #78aecf;"
                        "border-radius: 16px;} #fftNotice QLabel {background: transparent;"
                        "border: none; color: #123954;}"
                    )
                    layout = QtWidgets.QVBoxLayout(self.fft_notice)
                    layout.setContentsMargins(12, 8, 12, 8)
                    layout.setSpacing(4)
                    heading = QtWidgets.QLabel("FFT is disabled to reduce test time.")
                    guide = QtWidgets.QLabel("Main test is performed on the left graph.")
                    row = QtWidgets.QHBoxLayout()
                    row.setDirection(QtWidgets.QBoxLayout.LeftToRight)
                    arrow = QtWidgets.QLabel()
                    row.addWidget(arrow)
                    row.addWidget(guide, 1)
                    layout.addWidget(heading)
                    layout.addLayout(row)
                    for label in (heading, guide):
                        label.setAlignment(QtCore.Qt.AlignCenter)
                        label.setLayoutDirection(QtCore.Qt.LeftToRight)
                        label.setWordWrap(True)

                    def position_notice(*args):
                        rect = self.second_graphicsView.getViewBox().sceneBoundingRect()
                        w, h = int(rect.width() * .91), int(rect.height() * .64)
                        size = max(12, min(34, w // 23, h // 6))
                        for label, px in ((heading, size), (guide, size - 2)):
                            font = QtGui.QFont("Tahoma")
                            font.setPixelSize(px)
                            font.setBold(True)
                            label.setFont(font)
                        icon = QtGui.QPixmap(size * 3, size * 2)
                        icon.fill(QtCore.Qt.transparent)
                        painter = QtGui.QPainter(icon)
                        painter.setRenderHint(QtGui.QPainter.Antialiasing)
                        painter.setPen(QtCore.Qt.NoPen)
                        painter.setBrush(QtGui.QColor("#007b83"))
                        painter.scale(size, size)
                        painter.drawPolygon(QtGui.QPolygonF([
                            QtCore.QPointF(x, y) for x, y in (
                                (0, 1), (1, .12), (1, .76), (3, .76),
                                (3, 1.24), (1, 1.24), (1, 1.88)
                            )
                        ]))
                        painter.end()
                        arrow.setPixmap(icon)
                        center = self.second_graphicsView.mapFromScene(rect.center())
                        self.fft_notice.setGeometry(center.x() - w // 2, center.y() - h // 2, w, h)
                        self.fft_notice.raise_()

                    self.second_graphicsView.getViewBox().sigResized.connect(position_notice)
                    QtCore.QTimer.singleShot(0, position_notice)

                ###2

                ###1
                self.pushButton_save = QtWidgets.QPushButton(self.tab1)
                self.pushButton_save .setGeometry(
                    QtCore.QRect(int(self.winx_pro * setting_button_x * 8), int(self.winy_pro * setting_button_y),
                                 int(self.winx_pro * button_width), int(self.winy_pro * button_height_b)))
                self.pushButton_save .setObjectName("pushButton2")
                self.pushButton_save .setText("save")
                self.pushButton_save .setStyleSheet(buttoncss_B)
                self.pushButton_save .clicked.connect(self.save_click)
                ###2
                ###1
                self.pushButton_db = QtWidgets.QPushButton(self.tab1)
                self.pushButton_db .setGeometry(
                    QtCore.QRect(int(20), int(self.winy_pro * 745),
                                 int(35), int(self.winy_pro * button_height_b)))
                self.pushButton_db .setObjectName("pushButton2")
                self.pushButton_db .setText("dB")
                self.pushButton_db .setStyleSheet(buttoncss_B)
                self.pushButton_db .clicked.connect(self.db_click)
                ###2
                #######################QDoubleSpinBox

                ####QDoubleSpinBox1



               ##########tab2#######

                self.label_n = QtWidgets.QLabel(self.tab1)
                self.label_n.setGeometry(
                    QtCore.QRect(int(self.winx_pro * dspinbox_dis_x * 2 - self.winx_pro * 70),
                                 int(self.winy_pro * 80),
                                 int(self.winx_pro *850), int(self.winy_pro * 50)))

                self.label_n.setText("<< KIA Electromotor Part >>                  rotor test v2.0 ")
                self.label_n.setAlignment(QtCore.Qt.AlignRight)

                font = QtGui.QFont()
                font.setPointSize(16)
                font.setBold(True)
                font.setItalic(True)
                self.label_n.setFont(font)

                # Reserve ten slots for future setup names. The selected slot supplies both test ranges.
                self.setup_names = [""] * 10
                class SetupComboBox(QtWidgets.QComboBox):
                    def wheelEvent(self, event):
                        event.ignore()

                self.setup_combo = SetupComboBox(self.tab1)
                self.setup_combo.setGeometry(
                    int(self.winx_pro * 80), int(self.winy_pro * 80),
                    int(self.winx_pro * 440), int(self.winy_pro * 38))
                self.setup_combo.setAccessibleName("Test setup")
                self.setup_combo.setLayoutDirection(QtCore.Qt.LeftToRight)
                self.setup_combo.setMaxVisibleItems(10)
                self.setup_combo.setMinimumContentsLength(len("setup10: ") + 30)
                setup_font = QtGui.QFont("Consolas")
                setup_font.setPixelSize(max(14, int(18 * self.winx_pro)))
                setup_font.setBold(True)
                self.setup_combo.setFont(setup_font)
                self.setup_combo.setStyleSheet(
                    "QComboBox {background-color: #eef7ff; color: #123954; padding-left: 6px;}"
                    "QComboBox QAbstractItemView {background-color: white; color: #123954;"
                    "selection-background-color: #c4e6f5; selection-color: #123954;}"
                )
                for slot, name in enumerate(self.setup_names, start=1):
                    self.setup_combo.addItem(f"setup{slot}: {name[:30]}", slot)
                self.setup_combo.setCurrentIndex(read_last_program() - 1)

                ####


                ####QDoubleSpinBox9
                self.spinbox_samplingtime = QtWidgets.QDoubleSpinBox(self.tab1)
                self.spinbox_samplingtime.setReadOnly(False)
                self.spinbox_samplingtime.setStyleSheet(doublespinboxcss)
                self.spinbox_samplingtime.setGeometry(
                    QtCore.QRect(int(self.winx_pro * dspinbox_dis_x*2),
                                 int(self.winy_pro * setting_button_y),
                                 int(self.winx_pro * 50), int(self.winy_pro * spinbox_height)))
                self.spinbox_samplingtime.setAlignment(QtCore.Qt.AlignLeft)
                self.spinbox_samplingtime.setButtonSymbols(QtWidgets.QAbstractSpinBox.NoButtons)
                self.spinbox_samplingtime.setMaximum(spboxMaximum)
                self.spinbox_samplingtime.setDecimals(1)
                self.spinbox_samplingtime.setHidden(False)
                self.spinbox_samplingtime.setToolTip(str(pass_status))
                self.spinbox_samplingtime.setValue(samplingtime)
                self.spinbox_samplingtime.valueChanged.connect(self.sample_time_changed)

                # radio_button10
                self.label_resu = QtWidgets.QLabel(self.tab1)
                self.label_resu.setStyleSheet(labelcss)
                self.label_resu.setGeometry(
                    QtCore.QRect(int(self.winx_pro * dspinbox_dis_x * 2-self.winx_pro * 62),
                                 int(self.winy_pro * setting_button_y-45),
                                 int(self.winx_pro * 55), int(self.winy_pro * spinbox_height)))
                self.label_resu.setText("CNT:")
                self.label_resu.setHidden(False)
                self.label_resu.setAlignment(QtCore.Qt.AlignRight)
                ####QDoubleSpinBox9
                self.spinbox_data_in = QtWidgets.QDoubleSpinBox(self.tab1)
                self.spinbox_data_in.setReadOnly(False)
                self.spinbox_data_in.setStyleSheet(doublespinboxcss)
                self.spinbox_data_in.setGeometry(
                    QtCore.QRect(int(self.winx_pro * dspinbox_dis_x * 2),
                                 int(self.winy_pro * setting_button_y-50),
                                 int(self.winx_pro * 80), int(self.winy_pro * spinbox_height)))
                self.spinbox_data_in.setAlignment(QtCore.Qt.AlignLeft)
                self.spinbox_data_in.setButtonSymbols(QtWidgets.QAbstractSpinBox.NoButtons)
                self.spinbox_data_in.setMaximum(100000)
                self.spinbox_data_in.setDecimals(0)
                self.spinbox_data_in.setHidden(False)
                self.spinbox_data_in.setToolTip(str(pass_status))

                #self.spinbox_data_in.valueChanged.connect(self.sample_time_changed)
                #####
                self.label_presu = QtWidgets.QLabel(self.tab1)
                self.label_presu.setStyleSheet(labelcss)
                self.label_presu.setGeometry(
                    QtCore.QRect(int(self.winx_pro * dspinbox_dis_x * 2 + self.winx_pro * 90),
                                 int(self.winy_pro * setting_button_y - 45),
                                 int(self.winx_pro * 180), int(self.winy_pro * spinbox_height)))
                self.label_presu.setText(f"{0:.1f} < {0:.1f} < {0:.1f}")
                self.label_presu.setHidden(False)
                self.label_presu.setAlignment(QtCore.Qt.AlignRight)

                #####
                self.label_iresu = QtWidgets.QLabel(self.tab1)
                self.label_iresu.setStyleSheet(labelcss)
                self.label_iresu.setGeometry(
                    QtCore.QRect(int(self.winx_pro * dspinbox_dis_x * 2 + self.winx_pro * 440),
                                 int(self.winy_pro * setting_button_y - 45),
                                 int(self.winx_pro * 150), int(self.winy_pro * spinbox_height)))
                self.label_iresu.setText(f"{0:.1f} < {0.0:.1f} < {0:0.1f}")
                self.label_iresu.setHidden(False)
                self.label_iresu.setAlignment(QtCore.Qt.AlignRight)
                self.vrms_trimmed = None
                self.label_iresu.setAlignment(QtCore.Qt.AlignCenter)
                self.label_iresu.resize(int(self.winx_pro * 310), self.label_iresu.height())
                self.label_presu.setGeometry(int(self.winx_pro * 485), self.label_presu.y(),
                                             int(self.winx_pro * 248), self.label_presu.height())

                #####

                ##########tab2#############
            def tab2_int(self):
                global Motor_num, user_name, listWidget, spi3_rec, penl10, penl11, penl12, max_samlepack

                self.tab2 = QtWidgets.QWidget()
                self.tab2.setObjectName("tab1")
                ####

                #######

                self.program_editor = QtWidgets.QWidget(self.tab2)
                self.program_editor.setGeometry(int(75*self.winx_pro), 110,
                                                int(820*self.winx_pro), int(300*self.winy_pro))
                self.program_editor.setStyleSheet(
                    "QLabel, QLineEdit {font: bold 16pt 'Tahoma'; color: #123954;}"
                    "QLineEdit {background: white; border: 2px solid #78aecf;"
                    "border-radius: 6px; padding: 6px;}")
                grid = QtWidgets.QGridLayout(self.program_editor)
                self.program_title = QtWidgets.QLabel()
                grid.addWidget(self.program_title, 0, 0, 1, 2)
                self.program_name = QtWidgets.QLineEdit()
                self.program_name.setMaxLength(30)
                self.program_name.setPlaceholderText("Program name (up to 30 characters)")
                grid.addWidget(self.program_name, 0, 2, 1, 3)
                self.limit_inputs = {}
                for n, key in enumerate(LIMIT_KEYS):
                    edit = QtWidgets.QLineEdit()
                    edit.setAlignment(QtCore.Qt.AlignCenter)
                    self.limit_inputs[key] = edit
                    row, col = 1 + n // 2, 3 * (n % 2)
                    grid.addWidget(QtWidgets.QLabel(("Kmin", "Kmax", "Vmin", "Vmax")[n]), row, col)
                    grid.addWidget(edit, row, col + 1)
                for row, symbol in ((1, "K"), (2, "V")):
                    grid.addWidget(QtWidgets.QLabel(f"  <  {symbol}  <  "), row, 2)
                grid.setColumnStretch(1, 1)
                grid.setColumnStretch(4, 1)
                for slot in range(1, 11):
                    self.refresh_program(slot)
                self.voltage_banner = QtWidgets.QFrame(self.tab1)
                self.voltage_banner.setObjectName("voltageBanner")
                self.voltage_banner.setStyleSheet(
                    "#voltageBanner {background: #b51426; border-radius: 14px;}"
                    "#voltageBanner QLabel {color: white; background: transparent;}"
                    "#voltageBanner QPushButton {background: white; color: #971121;"
                    "font: bold 16pt Tahoma; padding: 6px 26px; border-radius: 6px;}")
                banner_layout = QtWidgets.QVBoxLayout(self.voltage_banner)
                banner_layout.setContentsMargins(26, 18, 26, 18)
                banner_layout.setSpacing(14)
                message = QtWidgets.QLabel("Voltage out of range")
                title_font = QtGui.QFont("Tahoma")
                title_font.setPixelSize(max(26, int(42 * self.winx_pro)))
                title_font.setBold(True)
                message.setFont(title_font)
                banner_layout.addWidget(message, 0, QtCore.Qt.AlignCenter)
                cancel = QtWidgets.QPushButton("Cancel")
                cancel.clicked.connect(self.voltage_banner.hide)
                banner_layout.addWidget(cancel, 0, QtCore.Qt.AlignCenter)
                self.voltage_banner.hide()
                self.setup_warning = QtWidgets.QMessageBox(self.tabWidget)
                self.setup_warning.setIcon(QtWidgets.QMessageBox.Warning)
                self.setup_warning.setWindowTitle("Invalid setup")
                self.setup_warning.setStandardButtons(QtWidgets.QMessageBox.Close)
                self.setup_warning.setTextFormat(QtCore.Qt.PlainText)
                self.result_slot = None
                self.setup_combo.currentIndexChanged.connect(self.select_setup)
                self.select_setup()

                self.result_list = QListWidget(self.tab2)
                self.result_list.setGeometry(QtCore.QRect(int(self.winx_pro * 1160), int(self.winy_pro * 500),
                                                                  int(self.winx_pro * 400), int(self.winy_pro * 250)))
                self.result_list.setStyleSheet("font-size: 8pt;")

                ###########################
                ###1
                self.pushButton_back2 = QtWidgets.QPushButton(self.tab2)
                self.pushButton_back2.setGeometry(
                    QtCore.QRect(int(self.winx_pro * setting_button_x), int(self.winy_pro * setting_button_y),
                                 int(self.winx_pro * button_width), int(self.winy_pro * button_height_b)))
                self.pushButton_back2.setObjectName("pushButton1")
                self.pushButton_back2.setText("back")
                self.pushButton_back2.setStyleSheet(buttoncss_B)
                self.pushButton_back2.clicked.connect(self.back2_click)
                ###2

                ###1
                self.pushButton_CNT_RES = QtWidgets.QPushButton(self.tab2)
                self.pushButton_CNT_RES.setGeometry(
                    QtCore.QRect(int(self.winx_pro * setting_button_x+250), int(self.winy_pro * setting_button_y),
                                 int(self.winx_pro * button_width), int(self.winy_pro * button_height_b)))
                self.pushButton_CNT_RES.setObjectName("pushButton1")
                self.pushButton_CNT_RES.setText("CNT=0")
                self.pushButton_CNT_RES.setStyleSheet(buttoncss_B)
                self.pushButton_CNT_RES.clicked.connect(self.pushButton_CNT_RES_click)
                ###2


            def sample_time_changed(self, value):
                global max_samlepack, fsampling, adcpack_size, samplingFrequency, receive_finish
                # samplingFrequency = fsampling * 1000
                #max_samlepack = round(samplingtime * samplingFrequency * 8 / adcpack_size)
                self.user_samplingtime = value
                self.spinbox_samplingtime.setValue(self.user_samplingtime)


                # print("samplingtime_changed",samplingtime)

            def update_status_label(self, value):
                if value == 1:
                    self.status_lbl.setText("RUN")
                    self.status_lbl.setStyleSheet("background-color: yellow; color: black; font-weight: bold;")
                else:
                    self.status_lbl.setText("STOP")
                    self.status_lbl.setStyleSheet("background-color: blue; color: white; font-weight: bold;")
            def select_setup(self, index=None):
                slot = self.setup_combo.currentData()
                data = self.refresh_program(slot)
                self.setup_limits = data["settings"] if data else None
                self.min_pow = self.setup_limits["mink"] if data else None
                self.max_pow = self.setup_limits["maxk"] if data else None
                if self.result_slot is None:
                    self.reset_readings()
                else:
                    self.show_ranges(final=True, notify=False)
                self.refresh_limit_lines()
                self.setup_warning.close()
                if self.setup_limits is None:
                    self.start_delay = 0
                    # Let the main window finish opening before the first warning.
                    QtCore.QTimer.singleShot(0, self.warn_invalid_setup)
                try:
                    save_last_program(slot)
                    self.setup_combo.setToolTip("")
                except OSError as exc:
                    self.setup_combo.setToolTip(f"Could not save last setup: {exc}")
                    print(f"Could not save last setup: {exc}")

            def warn_invalid_setup(self):
                if self.setup_limits is not None or self.setup_warning.isVisible():
                    return
                slot = self.setup_combo.currentData()
                reason = self.setup_combo.itemData(slot-1, QtCore.Qt.ToolTipRole)
                self.setup_warning.setText(
                    f"Setup {slot} is missing or invalid. Automatic start is disabled.")
                self.setup_warning.setInformativeText(
                    f"{program_path(slot).name}: {reason or 'File not found.'}\n"
                    "Select a valid setup or save new values in Setting.")
                self.setup_warning.open()

            def refresh_limit_lines(self):
                if self.setup_limits:
                    self.data_linew17.setValue(self.min_pow)
                    self.data_linew18.setValue(self.max_pow)
                    self.data_linew17.show()
                    self.data_linew18.show()
                    self.ThirdـgraphicsView.setYRange(self.min_pow - 60, self.max_pow + 20)
                else:
                    self.data_linew17.hide()
                    self.data_linew18.hide()

            def reset_readings(self):
                self.result_slot = None
                self.data_linew16.clear()
                self.refresh_limit_lines()
                self.P_min_220 = self.vrms_trimmed = None
                self.update_status_2label(0)

            def show_ranges(self, final=False, notify=True):
                self.voltage_banner.hide()
                limits = self.setup_limits or {}
                for label, low, high, value, unit in (
                    (self.label_presu, "mink", "maxk", self.P_min_220, "K"),
                    (self.label_iresu, "vmin", "vmax", self.vrms_trimmed, "V"),
                ):
                    reading = "—" if value is None or not math.isfinite(value) else f"{value:.1f}"
                    if limits:
                        text = f"{limits[low]} < {reading} < {limits[high]} {unit}"
                    else:
                        text = f"{reading} {unit} (No limits)"
                    label.setToolTip(text)
                    failed = (final and limits and value is not None and math.isfinite(value)
                              and not limits[low] < value < limits[high])
                    if failed:
                        label.setTextFormat(QtCore.Qt.RichText)
                        label.setText(
                            f'{limits[low]} &lt; <span style="background-color:#c51024;'
                            f'color:white;font-weight:bold;">{reading}</span> &lt; {limits[high]} {unit}')
                        if low == "vmin" and notify:
                            banner = self.voltage_banner
                            banner.adjustSize()
                            banner.move(self.tab1.rect().center() - banner.rect().center())
                            banner.show()
                            banner.raise_()
                    else:
                        label.setTextFormat(QtCore.Qt.PlainText)
                        label.setText(text)

            def ranges_ok(self):
                limits = self.setup_limits
                return bool(limits and self.P_min_220 is not None
                            and self.vrms_trimmed is not None
                            and limits["mink"] < self.P_min_220 < limits["maxk"]
                            and limits["vmin"] < self.vrms_trimmed < limits["vmax"])

            def lock_setup(self, locked):
                self.setup_combo.setEnabled(not locked)
                self.settings_button.setEnabled(not locked)

            def update_status_2label(self, value):
                if value:
                    if self.result_slot is not None:
                        return
                    self.result_slot = self.setup_combo.currentData()
                self.show_ranges(final=value != 0)
                if value == 0:
                    self.status_2lbl.setText(" ")
                    self.status_2lbl.setStyleSheet("background-color: white; color: white; font-weight: bold;")
                    self.y_statelist[4] = 0
                    self.y_statelist[5] = 0
                    self.buz_cnt = 0
                if value == 1:
                    self.status_2lbl.setText(f"GOOD · S{self.result_slot}")
                    self.status_2lbl.setStyleSheet("background-color: green; color: black; font-weight: black;")
                    self.y_statelist[4]=1
                    self.y_statelist[5] =0
                    self.buz_cnt=0
                    self.good_cnt+=1

                    with open("cer.txt", "w") as f:
                        f.write(str(self.good_cnt))

                if value == 2:
                    self.status_2lbl.setText(f"NO GO · S{self.result_slot}")
                    self.status_2lbl.setStyleSheet("background-color: red; color: white; font-weight: bold;")
                    self.y_statelist[4] = 0
                    self.y_statelist[5] = 1
                    self.buz_cnt = 15
            ################
            def low_pass_filter(self, signal, cutoff_freq, order, fs):
                global filtered_signal
                nyquist_freq = 0.5 * fs  # فرکانس نایکویست (نصف نرخ نمونه‌برداری)
                cutoff_normalized = cutoff_freq / nyquist_freq  # فرکانس قطع نرمال شده
                b, a = butter(order, cutoff_normalized, btype='low', analog=False, output='ba')
                filtered_signal = filtfilt(b, a, signal)
                # filtered_signal=abs(filtered_sig)
                return filtered_signal
            def test_fft(self):
                global signal2,samplingtime
                samplingFrequency = 12000
                fs = 12000
                duration = samplingtime # مدت زمان سیگنال
                # t = np.linspace(0, duration, int(duration * samplingFrequency), endpoint=False)
                t = np.arange(0,  duration,  1 / fs);

                signal2 = 10 * np.sin(2 * np.pi * 50 * t) + 6 * np.sin(2 * np.pi * 100 * t) + 6 * np.sin(
                    2 * np.pi * 150 * t)
                return signal2
            def fft_analyzer(self, amplitude1, samplingFrequency,vib_cutoff_freq_filter):
                global harmonic,frequencies_fft,timePeriod,max_harmonic_vib,f_max_har,amplitude
                f_main = 50
                cutoff_freq = vib_cutoff_freq_filter
                order = 9
                scaling_sample_rate =samplingFrequency
                #amplitude2 = self.low_pass_filter(amplitude1, cutoff_freq, order, scaling_sample_rate)
                sos = signal.butter(4,200, 'lp', fs=12000, output='sos')
                amplitude = signal.sosfilt(sos, amplitude1)
                fourierTransform = np.fft.fft(amplitude) / (len(amplitude) // 2)  # Normalize amplitude

                # fourierTransform = fourierTransform[range(int(len(amplitude) / 2))]  # Exclude sampling frequency
                frequencies_fft = np.fft.fftfreq(len(amplitude), 1 / samplingFrequency)
                # print("frequencies",frequencies)

                ref = max(abs(fourierTransform))
                tpCount = len(amplitude)
                timePeriod = tpCount / samplingFrequency  # time duration
                harmonic = np.array(abs(fourierTransform[0:int(timePeriod * samplingFrequency // 2)]))
                max_harmonic_vib = max(harmonic)
                f_max_har_index= np.where(harmonic == max_harmonic_vib)
                f_max_har=0#frequencies_fft[int(f_max_har_index[0])]

                return harmonic,  frequencies_fft,timePeriod,max_harmonic_vib,f_max_har,amplitude






            def moving_average(self, array, window_size):
                window = np.ones(window_size) / window_size
                return np.convolve(array, window, mode='valid')



            def diagram_refresh(self):
                global fin, y_rms_mean, deg, fulldeg_sample_mean, degbuff_mean, t_vect_tet_out, run
                global spi_rec, spi_rec2, rec_crc, speed_shaft, pos_shaft, watch_dog, watch_dog_count, sampl_countdis
                global psamling_cnt, refresh_diag, rec_buffmain2,rec_buffmain3,rec_buffmainch2 ,fsampling, data_analys_start
                global rec_buffmainadc1, rec_buffmainadc2, rec_buffmainadc3, rec_buffmainadc4, rec_buffmainadc5
                global rec_buffmainadc6, rec_buffmainadc7, rec_buffmainadc8, max_samlepack, rec_buffmainpulse
                global v1_gain, v2_gain, v3_gain, I1_gain, I2_gain, I3_gain, receive_finish, thd, spinbox_VTHD, spinbox_ITHD
                global dc_v_gain, dc_I_gain, samplingtime, adc_sel, pre_samplingtime
                global receive_finish, x_state, spinbox_VL, spinbox_IL, spinbox_Power, spinbox_PF
                global first_graphicsView, penl10, penl11, penl12, diagram_refresh_int, savebuff_loc, decibel
                global rec_buffmainadc12, rec_buffmainadc22, rec_buffmainadc32, rec_buffmainadc42, rec_buffmainadc52
                global rec_buffmainadc62, rec_buffmainadc72, rec_buffmainadc82, rec_buffmainadc83, rec_buffmainpulse2
                global frequencies_v, frequencies_i,vib_cutoff_freq_filter,speed_lower_bound,speed_upper_bound
                global scaling_time_durationn,scaling_sample_ratee,harmonic_i,harmonic_v,amplitude10,rec_u16buffch3
                global rec_8bit_len,rec_u16buff,packat_num,total_packByte,samplingFrequency,rec_u16buffch2,rec_u16buffch3


                rec_buffmainadc12 = [0]
                rec_buffmainadc22 = [0]
                rec_buffmainadc32 = [0]
                rec_buffmainadc42 = [0]
                rec_buffmainadc52 = [0]
                rec_buffmainadc62 = [0]
                rec_buffmainadc72 = [0]
                rec_buffmainadc82 = [0]
                rec_buffmainadc83 = [0]
                rec_buffmainpulse2 = [0]
                len_rec = 9 * [0]

                #print("bp filter done222")
                # if len(rec_buffmainadc1) > len(rec_buffmain2) or len(rec_buffmainadc1) == len(rec_buffmain2):
                if self.fft_displaymode == 1 and len(rec_buffmain2)>10:

                    ####
                    sos = signal.butter(8, [5, 70], btype='bp', fs=samplingFrequency, output='sos')

                    # sos = signal.butter(8,100, 'bp', fs=10000, output='sos')
                    rec_buffmainf1 = signal.sosfilt(sos, rec_buffmain3)
                    #print("band pass filter done")

                    ###
                    fft_vib1, vib1_freq, timePeriod_v1, max_harmonic_vib1, f_max_har1, amplitudeadc72 = self.fft_analyzer(
                        rec_buffmainf1, samplingFrequency, vib_cutoff_freq_filter)
                    ######################
                    # FFT
                    N = len(rec_buffmainf1)
                    fourier2 = np.fft.fft(rec_buffmainf1) / (N // 2)

                    # محور فرکانس
                    freqs = np.fft.fftfreq(N, 1 / samplingFrequency)

                    # نیمه مثبت FFT
                    half = N // 2
                    freqs = freqs[:half]
                    fft_vals = np.abs(fourier2[:half])


                    #####################
                    # self.data_linew13.setData(vib1_freq[0:int(timePeriod_v1 * samplingFrequency // 2)], fft_vib1)

                    if (decibel == 0):
                        self.data_linew14.setData(freqs, fft_vals)

                        self.second_graphicsView.setYRange(0,.2)
                        self.second_graphicsView.setXRange(0, 80)

                    if (decibel == 1):
                        ref_i = max(abs(fft_vib1))
                        self.data_linew13.setData(vib1_freq[0:int(timePeriod_v1 * samplingFrequency // 2)],
                                                  20 * np.log10(abs(fft_vib1) / ref_i))
                        lim1=len(fft_vib1)*[-55]
                        self.data_linew14.setData(vib1_freq[0:int(timePeriod_v1 * samplingFrequency // 2)], lim1)
                        self.second_graphicsView.setYRange(-70, 0)
                        self.second_graphicsView.setXRange(0,200)

                    max_freq = 80

                    # فقط بخش فرکانسی تا 60 هرتز را جدا می‌کنیم
                    idx_60 = np.where(freqs <= max_freq)[0]
                    freqs_60 = freqs[idx_60]
                    fft_60 = fft_vals[idx_60]

                    # پیدا کردن پیک‌ها
                    peaks, _ = signal.find_peaks(fft_60, height=np.max(fft_60) * 0.1)

                    # استخراج فرکانس و مقدار پیک‌ها
                    peak_freqs = freqs_60[peaks]
                    peak_vals = fft_60[peaks]

                    # چاپ پیک‌ها
                    #print("----- Peaks up to 60 Hz -----")
                    #for f, v in zip(peak_freqs, peak_vals):
                    #    print(f"Peak at {f:.2f} Hz   amplitude = {v:.4f}")

                    self.fundferq=7.2
                    self.fer_serch_band=3
                    peak_inputs = [
                        (self.fundferq, self.fer_serch_band, 0.01),  # فرکانس 7 هرتز، بازه ±3، ضریب 0.01
                        ((self.fundferq*2)+1, self.fer_serch_band, 3),  # فرکانس 14 هرتز، بازه ±2، ضریب 2
                        ((self.fundferq*3), self.fer_serch_band, .5),  # فرکانس 21 هرتز، بازه ±1، ضریب 1.5
                        ((self.fundferq * 4), self.fer_serch_band, 3),
                        ((self.fundferq * 5), self.fer_serch_band, .5),
                        ((self.fundferq * 6),self.fer_serch_band, 3),
                        ((self.fundferq * 7), self.fer_serch_band, .5),
                        ((self.fundferq * 8), self.fer_serch_band, 3),
                        ((self.fundferq * 9)-1, self.fer_serch_band, .5),
                        ((self.fundferq * 10), self.fer_serch_band, 3),
                          ]

                    total_sum, peak_results = self.multi_peak_sum(freqs, fft_vals, peak_inputs)

                    #print("----- Peak Results -----")
                    #for pf, pv, wv in peak_results:
                    #   print(f"Peak at {pf} Hz   Amp={pv}   Weighted={wv}")

                    #print("Final Sum =", total_sum)
                    self.alarm_total_sum = total_sum
                    #self.result_list.insertItem(0, f"res = {total_sum:.1f}")
                    row_text = ""  # یک رشته خالی برای ساخت سطر
                    row_text = f"res:{total_sum:.2f}   |   "
                    for pf, pv , wv in peak_results:
                        if pv is not None:
                            row_text += f"{pf:.1f} Hz A={pv:.2f}   |   "
                        else:
                            row_text += "NOT FOUND   |   "

                    # حذف جداکنندهٔ آخر
                    row_text = row_text.rstrip(" | ")

                    # اضافه کردن سطر کامل به بالای لیست
                    self.result_list.insertItem(0, row_text)

                    pf_list = []
                    pv_list = []

                    for pf, pv, wv in peak_results:
                        if pv is not None:  # اگر پیک پیدا شده بود
                            pf_list.append(pf)
                            pv_list.append(pv)


                    #########
                    freq_listb = [item[0] for item in peak_inputs]
                    #print(freq_listb)
                    freq_bins = freqs
                    f_s=self.fer_serch_band/2
                    #######



                    #print(self.max_harm_list)
                    ######
                    bands = [
                        (freq_listb[1]-f_s-1, freq_listb[1]+f_s, self.max_harm_list[1]),
                        (freq_listb[2] - f_s, freq_listb[2] + f_s, self.max_harm_list[2]),
                        (freq_listb[3] - f_s, freq_listb[3] + f_s, self.max_harm_list[3]),
                        (freq_listb[4] - f_s, freq_listb[4] + f_s, self.max_harm_list[4]),
                        (freq_listb[5] - f_s, freq_listb[5] + f_s, self.max_harm_list[5]),
                        (freq_listb[6] - f_s, freq_listb[6] + f_s, self.max_harm_list[6]),
                        (freq_listb[7] - f_s, freq_listb[7] + f_s, self.max_harm_list[7]),
                        (freq_listb[8] - f_s, freq_listb[8] + f_s, self.max_harm_list[8]),
                    ]
                    peak_mask = self.build_peak_mask(freq_bins, bands, self.max_harm_list[0])
                    self.data_linew19.setData(freq_bins, peak_mask)
                    self.data_linew19.setPen({'color': 'red', 'width': 2})
                    #self.second_graphicsView.plot(freq_bins, peak_mask, pen='r')

                    ###########
                    self.data_linew15.setData(pf_list, pv_list)

                    self.data_linew15.setSymbol('o')
                    self.data_linew15.setSymbolSize(10)

                    # حذف کامل خط
                    self.data_linew15.setPen(None)

                    # رنگ نقطه‌ها (نه خط!)
                    self.data_linew15.setSymbolPen(pg.mkPen('blue', width=2))
                    self.data_linew15.setSymbolBrush(pg.mkBrush('blue'))



                    ##########
                    # پیدا کردن نقاطی که FFT از ماسک بالاترند
                    exceed_idx = np.where(fft_vals > peak_mask)[0]

                    # چاپ نقاط بالاتر از حد
                    #print("----- Peaks Above Limit -----")
                    #if len(exceed_idx) > 0:
                        #for i in exceed_idx:
                            #print(f"Freq={freq_bins[i]:.2f} Hz   FFT={fft_vals[i]:.3f}   Limit={peak_mask[i]:.3f}")
                    #else:

                        #print("No peaks above limit.")
                    exceed_freqs = freq_bins[exceed_idx]
                    exceed_vals = fft_vals[exceed_idx]


                    ######3
                    self.data_linew20.setData(exceed_freqs, exceed_vals)

                    self.data_linew20.setSymbol('x')
                    self.data_linew20.setSymbolSize(15)

                    # حذف کامل خط
                    self.data_linew20.setPen(None)

                    # رنگ نقطه‌ها (نه خط!)
                    self.data_linew20.setSymbolPen(pg.mkPen('red', width=2))
                    self.data_linew20.setSymbolBrush(pg.mkBrush('red'))
                    ##########3

                    self.test_mstate = self.k1_stop

                    #####
                    res=0
                    if self.ranges_ok():
                        if self.mean_curr_dc < self.max_i and self.mean_curr_dc > self.min_i:
                            if len(exceed_idx) <1:
                                res=1
                    if res==1:
                        self.update_status_2label(1)
                    else:
                        self.update_status_2label(2)
                    self.lock_setup(False)
                    #self.y_state_timer=10
                    self.fft_displaymode = 0;
                    # self.data_linew11.setData(time,rec_buffmainadc52)
                    # self.data_linew12.setData(time, rec_buffmainadc62)

                    # self.first_graphicsView.setXRange(0, 500)

                    refresh_diag = 0
                if  receive_finish == 1 and packat_num>1:
                    #print("len")
                    num_ch_byt = num_ch * 2
                    if 1 == 1:

                        if packat_num!=total_packByte:

                            if self.test_mode == 0:
                                rec_buffmain2 =np.array(rec_u16buffch2[int((packat_num - 1) * rec_8bit_len / num_ch_byt):int(packat_num * rec_8bit_len / num_ch_byt)]).astype(np.int16)
                            if self.test_mode == 1:
                                rec_buffmain2 = np.array(rec_u16buff[
                                                         int((packat_num - 1) * rec_8bit_len / num_ch_byt):int(
                                                             packat_num * rec_8bit_len / num_ch_byt)]).astype(np.int16)
                            rec_buffmainch2 = np.array(rec_u16buffch2[int((packat_num - 1) * rec_8bit_len / num_ch_byt):int(packat_num * rec_8bit_len / num_ch_byt)]).astype(np.int16)
                            rec_buffmainch2 = rec_buffmainch2  * self.volt_gain
                            rec_buffmain2=rec_buffmain2*self.sen_gain
                            rec_buffmainch2=rec_buffmainch2
                            rec_buffmain3=rec_buffmain2
                            #rec_buffmainch3 = list(map(lambda x, y: x / (y + 0.0001),200000.1,rec_u16buffch3[int((packat_num - 1) * rec_8bit_len / 8):int(packat_num * rec_8bit_len / 8)]))
                            rec_buffmainch3 = np.array(rec_u16buffch3[int((packat_num - 1) * rec_8bit_len / num_ch_byt):int(packat_num * rec_8bit_len / num_ch_byt)]).astype(np.int16)
                            rec_buffmainch3 = rec_buffmainch3 * self.curr_gain
                            rec_buffmain32 = rec_buffmain2# * rec_buffmainch2
                            N = len(rec_buffmainch2)  # تعداد نمونه‌ها
                            dt = 1.0 / samplingFrequency  # فاصله زمانی بین نمونه‌ها

                            time2 = np.arange(0, N * dt, dt)  # آرایه زمان
                            self.data_linew11.setData(time2, rec_buffmainch2)
                            self.data_linew12.setData(time2,rec_buffmainch2)
                            if self.test_mode == 0:
                                self.data_linew10.setData(time2,rec_buffmainch3*100)
                                self.data_linew122.setData(time2, rec_buffmainch3*100)
                            if self.test_mode == 1:
                                self.data_linew10.setData(time2,rec_buffmainch3)
                                self.data_linew122.setData(time2, rec_buffmainch3)
                            self.first_graphicsView.setXRange(0, time2[-1])
                        else:
                            if self.test_mode == 0:
                                rec_buffmain2 =np.array(rec_u16buffch2[0:int(packat_num * rec_8bit_len /num_ch_byt)]).astype(np.int16)
                            if self.test_mode == 1:
                                rec_buffmain2 =np.array(rec_u16buff[0:int(packat_num * rec_8bit_len / num_ch_byt)]).astype(np.int16)
                            rec_buffmainch2 = np.array(rec_u16buffch2[0:int(packat_num * rec_8bit_len /num_ch_byt)]).astype(np.int16)
                            rec_buffmainch2 = rec_buffmainch2 * self.volt_gain
                            rec_buffmain2 = rec_buffmain2 * self.sen_gain
                            rec_buffmain3 = 500#rec_buffmain2#list(map(lambda x, y: x *1000/ (y + 0.0001), rec_buffmainch2,rec_buffmain2))
                            rec_buffmainch3 =  np.array(rec_u16buffch3[0:int(packat_num * rec_8bit_len /num_ch_byt)]).astype(np.int16)
                            rec_buffmainch3 = rec_buffmainch3 * self.curr_gain
                            filename = "max_harm_list.txt"

                            self.max_harm_list = []
                            with open(filename, "r") as f:
                                self.max_harm_list = [float(line.split(":")[1].strip()) for line in f]
                            if self.test_mode == 0:
                                #####filter#################
                                sos = signal.butter(8, [40, 60], btype='bp', fs=samplingFrequency, output='sos')
                                # sos = signal.butter(8,100, 'bp', fs=10000, output='sos')
                                rec_buffmainch22 = signal.sosfilt(sos, rec_buffmainch2)
                                rec_buffmainch33= signal.sosfilt(sos, rec_buffmainch3)
                                ############################
                                P_inst= (  rec_buffmainch22 )*(  rec_buffmainch33)
                                #############################
                                zero_crossings = np.where(np.diff(np.sign(rec_buffmainch22)) > 0)[0]  # عبور از منفی به مثبت
                                P_cycle = np.zeros_like(P_inst)

                                RMS_cycle = np.zeros_like(rec_buffmainch22)
                                P_cycle_220 = np.zeros_like(P_inst)  #

                                for k in range(len(zero_crossings) - 1):
                                    start = zero_crossings[k]
                                    end = zero_crossings[k + 1]

                                    # توان اکتیو سیکل
                                    P_avg = np.mean(P_inst[start:end])
                                    P_cycle[start:end] = P_avg

                                    # RMS ولتاژ سیکل
                                    Vrms = np.sqrt(np.mean(rec_buffmainch22[start:end] ** 2))
                                    RMS_cycle[start:end] = Vrms

                                    # اصلاح توان نسبت به 220 ولت
                                    if Vrms > 0:
                                        P_norm = P_avg * (220.0 / Vrms)**2
                                    else:
                                        P_norm = 0

                                    P_cycle_220[start:end] = P_norm
                                    P_cycle=P_cycle_220


                            if self.test_mode == 1:


                                rec_buffmain32 = rec_buffmain2#sensor
                                rec_buffmain3  =  rec_buffmain2#
                                min_len_rec = len(rec_buffmain2)

                                rec_buffmain2 = rec_buffmain2[0:min_len_rec]
                                rec_buffmainch2 = rec_buffmainch2[0:min_len_rec]

                                samplingFrequency = fsampling * 1000

                                samplingInterval = 1 / samplingFrequency;

                                beginTime = 0;
                                endTime = min_len_rec / samplingFrequency;

                                time = np.arange(beginTime, endTime, samplingInterval);

                                time = time[0:min_len_rec]  # [0:(len(time) - len_offset)]

                                self.data_linew10.setData(time, rec_buffmainch2)
                                self.data_linew11.setData(time, rec_buffmainch3)
                                self.data_linew12.setData(time, rec_buffmain32)
                                self.data_linew122.setData(time,rec_buffmain32)
                                self.first_graphicsView.setXRange(0, time[-1])
                                self.first_graphicsView.setYRange(-2, 40)
                                curr_a=  self.moving_average(rec_buffmainch3, window=500)
                                self.mean_curr_dc=np.mean(curr_a)
                                self.min_i= self.max_harm_list[16]
                                self.max_i = self.max_harm_list[17]
                                self.label_iresu.setToolTip(f"Current: {self.min_i} < {self.mean_curr_dc:.1f} < {self.max_i}")
                                self.fft_click()
                            if self.test_mode == 0:

                                rec_buffmain32 = P_cycle
                                rec_buffmain3 =  P_cycle
                                ##########
                                min_len_rec = len(rec_buffmain2)

                                rec_buffmain2 = rec_buffmain2[0:min_len_rec]
                                rec_buffmainch2 = rec_buffmainch2[0:min_len_rec]

                                samplingFrequency = fsampling * 1000

                                samplingInterval = 1 / samplingFrequency;

                                beginTime = 0;
                                endTime = min_len_rec / samplingFrequency;

                                time = np.arange(beginTime, endTime, samplingInterval);

                                time = time[0:min_len_rec]  # [0:(len(time) - len_offset)]

                                self.data_linew10.setData(time, RMS_cycle)
                                self.data_linew11.setData(time, rec_buffmainch22)
                                self.data_linew12.setData(time, rec_buffmain32)
                                self.data_linew122.setData(time, rec_buffmainch33*100)
                                self.first_graphicsView.setXRange(0, time[-1])
                                self.first_graphicsView.setYRange(-330, 330)
                                ##########
                                data1 = self.moving_average(P_cycle, window=200)
                                start_trim, end_trim = 5000, 800
                                data1 = self.trim_edges(data1, start_trim=start_trim, end_trim=end_trim)
                                # RMS of filtered voltage samples, independent of power normalization.
                                voltage_window = rec_buffmainch22[start_trim:-end_trim]
                                self.vrms_trimmed = None
                                if voltage_window.size and np.isfinite(voltage_window).all():
                                    self.vrms_trimmed = float(np.sqrt(np.mean(voltage_window ** 2)))

                                p2p_1 = np.max(data1) - np.min(data1)
                                self.P_min_220 = np.min(data1)
                                #self.spinbox_data_in.setValue(P_min_220)
                                N = len(data1)  # تعداد نمونه‌ها
                                dt = 1.0 / samplingFrequency  # فاصله زمانی بین نمونه‌ها

                                time2 = np.arange(N) * dt
                                self.data_linew16.setData(time2, data1)
                                self.refresh_limit_lines()
                                self.show_ranges()
                                self.test_mstate = self.k3_stop






                    # print(len(time),len(rec_buffmain2),'nnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnn')
                    if self.graph1_displaymode == self.three_Linecurrent and receive_finish == 1:  # receive_finish==1:
                        #samplingtime = self.user_samplingtime


                        #self.first_graphicsView.setYRange(0, 66000)
                        #self.first_graphicsView.setXRange(0, 1)


                        refresh_diag = 0
                        # I1 = rmsValue(rec_buffmainadc42, len(rec_buffmainadc42))
                        # I2 = rmsValue(rec_buffmainadc52, len(rec_buffmainadc52))
                        # I3 = rmsValue(rec_buffmainadc62, len(rec_buffmainadc62))
                        # I_ave = (I1 + I2 + I3) / 3
                        # self.spinbox_IL.setValue(I_ave)

                    if self.graph1_displaymode == self.FFT_voltage:  # and fft_finish==1:#receive_finish==1:

                       pass




                    if receive_finish == 1 and 1==2:

                            if self.test_state == self.runing:

                                with open(savebuff_loc, 'w') as fp:
                                    for i in range(len(rec_buffmain2)):
                                       fp.write("%s\n" % (rec_buffmain2[i]))
                                print("save done")

                            #self.Reset_Device_click()
                    receive_finish = 3

                    # self.data_linew16.setData(time, rec_buffmainadc72)
                    # self.data_linew17.setData(time, rec_buffmainadc82)
                    # print("s")
                    # print(len(rec_buffmain),len(rec_buffmain2))

                # print(rec_buffmain)

                # amplitude2 = 311.12/2*np.sin((2 * np.pi * signal2Frequency * time)+(90*np.pi/180))

                # print('refresh_diag', refresh_diag)

            #################

                # print("done")
            def moving_average(self,x, window=20):
                return np.convolve(x, np.ones(window) / window, mode='same')

            def trim_edges(self, arr, start_trim=5000, end_trim=800):
                # اگر طول آرایه کافی باشد
                if len(arr) > (start_trim + end_trim):
                    return arr[start_trim: len(arr) - end_trim]
                else:
                    return arr  # اگر کوتاه بود، دست نمی‌زنیم

            def dismiss_connection_error(self):
                self.dismissed_link_epoch = self.seen_link_epoch
                self.link_banner.hide()

            def update(self):
                with link_lock:
                    if link_failures and self.dismissed_link_epoch != link_epoch:
                        self.link_title.setText("Connection error\nPlease restart program")
                        self.link_banner.adjustSize()
                        self.link_banner.move(self.centralwidget.rect().center()
                                              - self.link_banner.rect().center())
                        self.link_banner.show()
                        self.link_banner.raise_()
                    elif link_ready:
                        self.link_banner.hide()
                    if self.seen_link_epoch != link_epoch:
                        self.seen_link_epoch = link_epoch
                        self.sync_input = True
                        self.start_delay = self.delay_cnt = self.next_mstate = 0
                        self.test_mstate = self.k1_stop_b
                        self.test_mode = self.fft_displaymode = 0
                        self.y_statelist[:] = [0] * len(self.y_statelist)
                        # Never restore physical outputs after a link failure.
                        self.buz_cnt = 0
                        if self.result_slot is None:
                            self.reset_readings()
                        self.Progressbar.setValue(0)
                        self.lock_setup(False)
                    self.pushButton_setting.setEnabled(link_ready)
                    if not link_ready:
                        return
                    if self.sync_input:
                        self.pre_input_state = ~(packat_data1 >> 8) & 1
                        self.update_status_label(self.pre_input_state)
                        self.sync_input = False
                    self.update_connected()

            def update_connected(self):
                # print(self.test_state)
                global adc_sel, testPower,rotor_Eccentric,rotor_d_ok, pwm_set, samplingtime, samplingFrequency, adcpack_size, x_state, receive_finish
                global psamling_cnt, psamling_cnt_pre, max_samlepack, max_samlepack_pre,total_packByte,packat_num,adc_state,fsampling,rec_8bit_len
                global y_state
                #self.y_statelist[6] = 0
                #self.spinbox_data_in.setValue(self.mean_curr_ds)
                self.spinbox_data_in.setValue(self.good_cnt)
                ###### main control ###################3
                if self.test_mstate == self.delay_state:
                    if self.delay_cnt > 0 :
                        self.delay_cnt = self.delay_cnt - 1
                    if self.delay_cnt == 0:
                        self.test_mstate = self.next_mstate
                        self.next_state = 0
                ####
                if self.test_mstate == self.k3_close:
                    self.lock_setup(True)
                    self.y_statelist[1]=0 #k3
                    self.y_statelist[2] = 0  # k1
                    self.y_statelist[3] = 0  # k2
                    self.y_statelist[0] = 0  # k4=off
                    self.delay_cnt = 2
                    self.next_mstate= self.k3_close_b
                    self.test_mstate = self.delay_state
                    self.test_mode=0
                    self.first_graphicsView.setYRange(-320, 320)
                    self.sample_time_changed(4)
                #####
                if self.test_mstate == self.k3_close_b:
                    self.y_statelist[1] = 1  # k3
                    self.delay_cnt = 8
                    self.next_mstate = self.k3_close_c
                    self.test_mstate = self.delay_state
                if self.test_mstate == self.k3_close_c:
                    self.startclick(automatic=True)
                    self.test_mstate = self.k3_close_d
                if self.test_mstate == self.k3_close_d:
                    self.test_mstate = self.k3_close_d
                if self.test_mstate == self.k3_stop:
                    self.y_statelist[1] = 0  # k3
                    self.test_mstate = self.delay_state
                    self.delay_cnt = 3
                    if single_test == 0:

                        self.next_mstate = self.k2_close

                    if single_test == 1:
                        self.next_mstate = self.k1_stop
                        #####
                        self.update_status_2label(1 if self.ranges_ok() else 2)
                        self.lock_setup(False)
                        # self.y_state_timer=10
                        self.fft_displaymode = 0;
                        # self.data_linew11.setData(time,rec_buffmainadc52)
                        # self.data_linew12.setData(time, rec_buffmainadc62)

                        # self.first_graphicsView.setXRange(0, 500)

                        refresh_diag = 0

                if self.test_mstate == self.k2_close:
                    self.y_statelist[3] = 1  # k2
                    self.delay_cnt = 3
                    self.next_mstate = self.k1_close
                    self.test_mstate = self.delay_state
                if self.test_mstate == self.k1_close:
                    self.y_statelist[2] = 1  # k1
                    self.sample_time_changed(5)
                    self.test_mode = 1

                    self.delay_cnt = 10
                    self.next_mstate =  self.k1_close_b
                    self.test_mstate = self.delay_state
                if self.test_mstate == self.k1_close_b:
                    self.startclick(automatic=True)
                    self.first_graphicsView.setYRange(-2, 40)
                    self.test_mstate = self.k1_close_c

                if self.test_mstate == self.k1_close_c:
                    self.test_mstate = self.k1_close_c

                if self.test_mstate == self.k1_stop:
                    self.y_statelist[2] = 0  # k1
                    self.y_statelist[0] = 1  # k4=off
                    self.delay_cnt = 5
                    self.next_mstate = self.k1_stop_b
                    self.test_mstate = self.delay_state
                if self.test_mstate == self.k1_stop_b:
                    self.y_statelist[2] = 0  # k1
                    self.y_statelist[3] = 0  # k2
                    self.y_statelist[0] = 0  # k4=off
                    self.y_statelist[1] = 0  # k3

                if self.test_mstate == self.stop_mstate:
                    self.y_statelist[0] = 0  # k4=off
                    self.y_statelist[1] = 0  # k3





                #y_state +=1
                ###


                ###############
                if self.y_statelist[0] == 0:
                    y_state = y_state& ~0x0001
                else:
                    y_state = y_state | 0x0001
                if self.y_statelist[1] == 0:
                    y_state =  y_state & ~0x0002
                else:
                    y_state =  y_state | 0x0002
                if self.y_statelist[2] == 0:
                    y_state =  y_state & ~0x0004
                else:
                    y_state =  y_state | 0x0004
                if self.y_statelist[3] == 0:
                    y_state =  y_state & ~0x0008
                else:
                    y_state =  y_state | 0x0008
                if self.y_statelist[4] == 0:
                    y_state =  y_state & ~0x0010
                else:
                    y_state =  y_state | 0x0010
                if self.y_statelist[5] == 0:
                    y_state = y_state & ~0x0020
                else:
                    y_state = y_state | 0x0020
                if self.y_statelist[6] == 0:
                    y_state =  y_state & ~0x0040
                else:
                    y_state =  y_state | 0x0040
                ####
                ####
                if self.buz_cnt > 0:
                    self.buz_cnt -=1
                    self.y_statelist[6]=1
                else:
                    self.y_statelist[6]=0
                ####
                #self.Progressbar_label.setText(f'sample: {int(psamling_cnt * 100 / max_samlepack)}%')
                #psamling_cnt_pre = psamling_cnt

                numb1=int(self.user_samplingtime*1000/(rec_8bit_len / (num_ch*2) / fsampling))

                if numb1<1:
                    numb1=1
                if not adc_state and receive_finish != 1:
                    total_packByte=numb1

                if adc_state==1 or (packat_num > 0 and packat_num<total_packByte):
                    self.Progressbar.setMaximum(total_packByte)
                    self.Progressbar.setValue(packat_num)

                if self.tabWidget.currentIndex() == 2:
                    self.diag_tab_refresh()
                if self.tabWidget.currentIndex() == 0:
                    self.diagram_refresh()

                #self.spinbox_data_in.setValue(packat_data1)
                self.input_state = ~(packat_data1 >> 8) & 0x0001
                self.adc_state=(packat_data1 >> 9) & 0x000f
                #self.spinbox_data_in.setValue( self.alarm_total_sum)
                #self.spinbox_data_in.setValue(self.adc_state)
                if (self.pre_input_state != self.input_state):
                    self.pre_input_state = self.input_state
                    self.update_status_label(self.input_state)
                    if (self.setup_limits is not None and self.input_state == 1
                            and self.test_mstate == self.k1_stop_b
                            and self.tabWidget.currentIndex() == 0 and self.setup_combo.isEnabled()):
                        self.lock_setup(True)
                        self.reset_readings()
                        self.start_delay = 10

                if self.setup_limits is None:
                    self.start_delay = 0
                elif self.start_delay > 0:
                    self.start_delay -= 1
                    if self.start_delay == 1:
                        self.test_mstate = self.k3_close

                if self.pre_test_mode != self.test_mode :
                    self.pre_test_mode = self.test_mode
                    if self.test_mode == 0:
                        pass#self.second_graphicsView.hide()

            def build_peak_mask(self,freqs, bands, default_amp=.8):
                # شروع با مقدار پیش‌فرض
                mask = np.ones_like(freqs) * default_amp

                # اعمال باندهای تعریف‌شده
                for (f_start, f_end, amp) in bands:
                    idx = np.where((freqs >= f_start) & (freqs <= f_end))[0]
                    mask[idx] = amp

                return mask


            def multi_peak_sum(self,freqs, amps, peak_list):
                """
                peak_list = [
                    (f_target, search_range, weight),
                    (f_target2, search_range2, weight2),
                    ...
                ]
                """
                total_sum = 0
                results = []

                for (f_target, search_range, weight) in peak_list:

                    # محدوده جستجو
                    f_low = f_target - search_range
                    f_high = f_target + search_range

                    # پیدا کردن نقاط داخل محدوده
                    idx = np.where((freqs >= f_low) & (freqs <= f_high))[0]

                    if len(idx) == 0:
                        results.append((f_target, None, 0))
                        continue

                    # پیدا کردن بزرگ‌ترین پیک
                    local_amps = amps[idx]
                    max_idx = idx[np.argmax(local_amps)]

                    peak_freq = freqs[max_idx]
                    peak_val = amps[max_idx]

                    # اعمال ضریب
                    weighted_val = peak_val * weight

                    # جمع کردن
                    total_sum += weighted_val

                    results.append((peak_freq, peak_val, weighted_val))

                return total_sum, results
            def find_fundamental_peak(frequencies, amplitudes, f_base, search_range=3):
                # محدوده جستجو
                f_low = f_base - search_range
                f_high = f_base + search_range

                # پیدا کردن نقاط داخل محدوده
                idx = np.where((frequencies >= f_low) & (frequencies <= f_high))[0]
                if len(idx) == 0:
                    return None, None

                # پیدا کردن بزرگ‌ترین پیک در این محدوده
                local_amps = amplitudes[idx]
                max_idx = idx[np.argmax(local_amps)]

                return frequencies[max_idx], amplitudes[max_idx]

            def compute_thd(frequencies, amplitudes, f_fund, max_freq=55):
                harmonics = []
                harmonic_freqs = []

                # هارمونیک‌ها: 2×fund, 3×fund, ...
                n = 2
                while n * f_fund <= max_freq:
                    target = n * f_fund

                    # پیدا کردن نزدیک‌ترین پیک به هارمونیک
                    idx = np.where((frequencies >= target - 1) & (frequencies <= target + 1))[0]
                    if len(idx) > 0:
                        peak_val = amplitudes[idx[np.argmax(amplitudes[idx])]]
                        harmonics.append(peak_val)
                        harmonic_freqs.append(target)

                    n += 1

                # THD
                if len(harmonics) == 0:
                    return 0, [], []

                thd = np.sqrt(np.sum(np.array(harmonics) ** 2)) / amplitudes[np.argmax(amplitudes)]

                return thd, harmonic_freqs, harmonics
            def settingclick(self):
                self.tabWidget.setCurrentIndex(1)

            def turn_off_click(self):
                global raspi_offen
                raspi_offen = 1

            def backt2click(self):
                global pass_correct
                self.tabWidget.setCurrentIndex(0)
                self.pushButton_pass.show()
                pass_correct = 2
                self.un_pass_setting()
            def backt3click(self):
                global pass2_correct
                self.tabWidget.setCurrentIndex(1)
                self.pushButton_pass2.show()
                pass2_correct = 2
                self.un_pass2_setting()

            def setting2click(self):
                self.tabWidget.setCurrentIndex(2)


            def diagclick(self):
                self.tabWidget.setCurrentIndex(3)

            def backt4click(self):
                self.tabWidget.setCurrentIndex(1)

            def sample_fft_chart(self, x):
                # Generate sample data
                fs = 1000  # Sample rate (Hz)
                t = np.arange(0, 1, 1 / fs)  # Time vector
                f = 5  # Frequency of the signal (Hz)
                # x = np.sin(2 * np.pi * 50 * t)+np.sin(2 * np.pi * 300 * t) +.5*(np.sin(1 * np.pi * 200 * t) ) # Signal

                # Perform FFT
                fft = np.fft.fft(x)
                freq = np.fft.fftfreq(len(x), 1 / fs)

                # Create a bar chart using Matplotlib
                # plt.bar(freq, np.abs(fft))
                plt.bar(freq, np.abs(fft), width=2)  # Increase the width of the bars
                # plt.xlabel('Frequency (Hz)')
                # plt.ylabel('Amplitude')
                plt.xlim(0, fs / 2)
                # plt.title('FFT')



            def threevolt_click(self):
                global receive_finish, penl10, penl11, penl12

                new_event = "scope1 displays 3_Phase Line voltage"
                self.listWidget.insertItem(0, new_event)
                self.graph1_displaymode = self.three_Linevolt
                self.first_graphicsView.enableAutoRange(axis=pg.ViewBox.XAxis)

                self.pushButton_3ph_Line_v.setStyleSheet(
                    buttoncss_B + """QPushButton{background-color:#647BFC;}""" + """QPushButton:hover{background-color:#647BFC}""")
                self.pushButton_3ph_Line_I.setStyleSheet(buttoncss_B)
                self.pushButton_Voltage_FFT.setStyleSheet(buttoncss_B)
                self.pushButton_Current_FFT.setStyleSheet(buttoncss_B)
                self.first_graphicsView.removeItem(self.data_linew10)
                self.first_graphicsView.removeItem(self.data_linew11)
                self.first_graphicsView.removeItem(self.data_linew12)
                self.data_linew10 = self.first_graphicsView.plot(pen=penl10)
                self.data_linew11 = self.first_graphicsView.plot(pen=penl11)
                self.data_linew12 = self.first_graphicsView.plot(pen=penl12)
                receive_finish = 2

            def threecurrent_click(self):

                global receive_finish, penl10, penl11, penl12
                new_event = "scope1 displays 3_Phase Line current"

                self.graph1_displaymode = self.three_Linecurrent
                self.first_graphicsView.enableAutoRange(axis=pg.ViewBox.XAxis)


                self.first_graphicsView.removeItem(self.data_linew10)
                self.first_graphicsView.removeItem(self.data_linew11)
                self.first_graphicsView.removeItem(self.data_linew12)
                self.data_linew10 = self.first_graphicsView.plot(pen=penl10)
                self.data_linew11 = self.first_graphicsView.plot(pen=penl11)
                self.data_linew12 = self.first_graphicsView.plot(pen=penl12)
                receive_finish = 2

            def FFTvoltageA_B_click(self):
                global receive_finish, pen10

                new_event = "scope1 displays FFT Voltage phase A_B"
                self.listWidget.insertItem(0, new_event)
                self.graph1_displaymode = self.FFT_voltage
                self.first_graphicsView.enableAutoRange(axis=pg.ViewBox.XAxis)

                self.pushButton_3ph_Line_I.setStyleSheet(buttoncss_B)
                self.pushButton_3ph_Line_v.setStyleSheet(buttoncss_B)
                self.pushButton_Voltage_FFT.setStyleSheet(
                    buttoncss_B + """QPushButton{background-color:#647BFC;}""" + """QPushButton:hover{background-color:#647BFC}""")
                self.pushButton_Current_FFT.setStyleSheet(buttoncss_B)
                self.first_graphicsView.removeItem(self.data_linew10)
                self.first_graphicsView.removeItem(self.data_linew11)
                self.first_graphicsView.removeItem(self.data_linew12)
                self.data_linew10 = self.first_graphicsView.plot(pen=penl10)

                receive_finish = 2

            def FFTcurrentA_B_click(self):
                global receive_finish, pen10
                new_event = "scope1 displays FFT Current phase A_B"
                self.listWidget.insertItem(0, new_event)
                self.graph1_displaymode = self.FFT_current
                self.first_graphicsView.enableAutoRange(axis=pg.ViewBox.XAxis)

                self.pushButton_3ph_Line_I.setStyleSheet(buttoncss_B)
                self.pushButton_3ph_Line_v.setStyleSheet(buttoncss_B)
                self.pushButton_Voltage_FFT.setStyleSheet(buttoncss_B)
                self.pushButton_Current_FFT.setStyleSheet(
                    buttoncss_B + """QPushButton{background-color:#647BFC;}""" + """QPushButton:hover{background-color:#647BFC}""")
                self.first_graphicsView.removeItem(self.data_linew10)
                self.first_graphicsView.removeItem(self.data_linew11)
                self.first_graphicsView.removeItem(self.data_linew12)
                self.first_graphicsView.removeItem(self.data_linew12)
                self.data_linew10 = self.first_graphicsView.plot(pen=penl10)

                receive_finish = 2
            def pushButton_CNT_RES_click(self):
                self.good_cnt = 0

                with open("cer.txt", "w") as f:
                    f.write(str(self.good_cnt))
            def refresh_program(self, slot):
                try:
                    data = read_program(slot)
                except (OSError, ValueError, OverflowError) as exc:
                    self.setup_combo.setItemText(slot-1, f"setup{slot}: [invalid]")
                    self.setup_combo.setItemData(slot-1, str(exc), QtCore.Qt.ToolTipRole)
                    return None
                name = data["program_name"] if data else ""
                self.setup_names[slot-1] = name
                self.setup_combo.setItemText(slot-1, f"setup{slot}: {name}")
                self.setup_combo.setItemData(slot-1, "", QtCore.Qt.ToolTipRole)
                return data

            def back2_click(self):
                box = QtWidgets.QMessageBox
                slot = self.edit_slot
                answer = box.question(self.tab2, "Program settings",
                                      f"Save changes to setup{slot}?",
                                      box.Save | box.Discard | box.Cancel, box.Cancel)
                if answer == box.Save:
                    try:
                        limits = {key: float(edit.text().strip().replace(",", ".").replace("٫", "."))
                                  for key, edit in self.limit_inputs.items()}
                        write_program(slot, self.program_name.text(), limits)
                    except (ValueError, OSError, OverflowError) as exc:
                        box.warning(self.tab2, "Cannot save program", str(exc))
                        return
                    self.select_setup()
                    if self.setup_limits is None:
                        return
                elif answer != box.Discard:
                    return
                else:
                    self.select_setup()
                self.tabWidget.setCurrentIndex(0)

            def set1_click(self):
                slot = self.setup_combo.currentData()
                self.edit_slot = slot
                data = self.refresh_program(slot)
                error = self.setup_combo.itemData(slot-1, QtCore.Qt.ToolTipRole)
                if error:
                    box = QtWidgets.QMessageBox
                    if box.warning(self.tab1, "Invalid program",
                                   f"{error}\nOpen a blank form? Saving will replace {program_path(slot).name}.",
                                   box.Yes | box.No, box.No) != box.Yes:
                        return
                self.program_title.setText(f"Setup {slot}  /  Name")
                self.program_name.setText(data["program_name"] if data else "")
                for key, edit in self.limit_inputs.items():
                    edit.setText(str(data["settings"][key]) if data else "")
                self.tabWidget.setCurrentIndex(1)
                self.program_name.setFocus()

            def startclick(self, checked=False, *, automatic=False):
                global packat_num, adc_state, motor_state, capture_id, receive_finish, total_packByte
                with link_lock:
                    if not link_ready or self.seen_link_epoch != link_epoch or self.sync_input:
                        return
                    if not automatic:
                        if not self.setup_combo.isEnabled():
                            return
                        self.test_mode = 0
                        self.reset_readings()
                    self.lock_setup(True)
                    capture_id += 1
                    total_packByte = max(1, int(self.user_samplingtime * 1000 * fsampling
                                               / (rec_8bit_len / (num_ch * 2))))
                    receive_finish = packat_num = 0
                    motor_state = adc_state = 1

            def stopclick(self):
                if x_state[5] == 0 and self.test_state != self.dc_intA:
                    self.test_state = self.stop_intA

            def save_click(self):
                global rec_buffmain3savebuff_loc
                if len(rec_buffmain2)>10:
                    with open(savebuff_loc, 'w') as fp:
                        for i in range(len(rec_buffmain3)):
                            fp.write("%s\n" % (rec_buffmain3[i]))
                    print("save done")
            def fft_click(self):
                global  motor_state
                motor_state = 2

                self.fft_displaymode=1

            def db_click(self):
                global  decibel
                if decibel==0:
                    decibel=1
                elif decibel==1:
                    decibel=0
                print(decibel)
            def Autostart_click(self):
                self.pushButton_Reset.setStyleSheet(buttoncss_B + """QPushButton{background-color:#64fce0;}"""
                                                    + """QPushButton:hover{background-color: #e5fa6 }""")

            def show_message_box(self):
                global Motor_num

                msg_box = QMessageBox()
                msg_box.setWindowTitle("Motor ID")
                msg_box.setText("Motor Name is Ok?< br>< br>" + str(Motor_num))
                # msg_box.setIconPixmap(QIcon("path/to/icon.png").pixmap(64, 64))  # تغییر آیکون به یک تصویر
                msg_box.addButton(QMessageBox.Yes)
                msg_box.addButton(QMessageBox.No)
                result = msg_box.exec()

                if result == QMessageBox.Yes:
                    self.saveFileDialog()
                    # print("بله را انتخاب کردید.")


            def Rotor_inspection_int_fun(self):
                pass

            def Rotor_inspection_click(self):
                global max_samlepack

                if self.test_state == self.stop:
                    self.Rotor_inspection_int = 1
                    self.test_state = self.rotor_intA
                    self.Progressbar.setMaximum(max_samlepack)

            def Motor_serialnum_changed(self):
                global Motor_num
                Motor_num = self.Motor_serialnum.text()

            def user_name_changed(self):
                global user_name
                user_name = self.user_name.text()

            def freerunning_time_changed(self):
                pass

            def Startup_time_changed(self):
                pass

            def Rinspection_time_changed(self):
                pass

            def scopeswitch_time_changed(self):
                pass

            # print(self.comboBox.currentIndex())
            def retranslateUi(self, MainWindow):
                _translate = QtCore.QCoreApplication.translate
                MainWindow.setWindowTitle(_translate("MainWindow", "data loger.v1.1"))

                self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab1), _translate("MainWindow", "t1"))

        ###################################################################################

        if __name__ == "__main__":
            import sys

            app = QtWidgets.QApplication(sys.argv)
            MainWindow = QtWidgets.QMainWindow()
            ui = Ui_MainWindow()
            ui.setupUi(MainWindow)
            MainWindow.showFullScreen()

            sys.exit(app.exec_())


########################################################3
LINK_TIMEOUT = 2.0
LINK_RETRY_DELAY = 1.0
link_lock = thread.RLock()
link_ready = False
link_failures = 0
link_epoch = 0
capture_id = 0


def read_reply(client, size):
    import struct
    import time
    deadline = time.monotonic() + LINK_TIMEOUT
    frame = bytearray()
    while len(frame) < size + 256:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("FPGA reply timeout")
        client.settimeout(remaining)
        chunk = client.recv(size + 256 - len(frame))
        if not chunk:
            raise ConnectionError("FPGA closed the connection")
        frame.extend(chunk)
    first, second, status = struct.unpack_from("<HHH", frame, size)
    if not frame.endswith(b"end"):
        raise ValueError("Invalid FPGA frame terminator")
    return frame, first, second, status


def thread2():
    import time
    import socket
    import struct
    global packat_num, adc_state, receive_finish, motor_state, packat_data1, y_state
    global link_ready, link_failures, link_epoch

    while True:
        try:
            with socket.create_connection(("192.168.1.10", 7), timeout=LINK_TIMEOUT) as client:
                mismatch_since = None
                while True:
                    with link_lock:
                        seq, count, generation = packat_num, total_packByte, capture_id
                        # First poll of every connection must request all outputs off.
                        if not link_ready:
                            seq = 4096
                            cmd = [seq, 0, count + 2, 0, 1, 0, 7, 8, 9, 8, 9, 10, 11, 12, 13]
                        else:
                            cmd = [seq, adc_state, count + 2, motor_state, motor_state + 1,
                                   y_state, 7, 8, 9, 8, 9, 10, 11, 12, 13]
                    client.settimeout(LINK_TIMEOUT)
                    client.sendall(json.dumps({"a": cmd}).encode())
                    frame, first, second, status = read_reply(client, rec_8bit_len)
                    with link_lock:
                        if generation != capture_id or seq != packat_num:
                            continue  # Response to a poll issued before the new acquisition.
                        # 4096 is an idle poll, not a sample index. Some controllers
                        # return the last sample index in both fields during idle.
                        idle = seq == 4096 and not adc_state
                        if first != second or (not idle and first != seq):
                            # Retry the same index on the same socket. Do not publish
                            # status or any samples from an out-of-order response.
                            now = time.monotonic()
                            if mismatch_since is None:
                                mismatch_since = now
                            elif now - mismatch_since >= LINK_TIMEOUT:
                                raise ValueError(f"FPGA sequence stalled: requested {seq}, received {first}/{second}")
                            continue
                        mismatch_since = None
                        if seq < count and adc_state == 1:
                            stride = num_ch * 2
                            samples = rec_8bit_len // stride
                            start = seq * samples
                            stop = start + samples
                            if stop > min(map(len, (rec_u16buff, rec_u16buffch2, rec_u16buffch3))):
                                raise ValueError("Capture exceeds channel buffer capacity")
                            words = struct.unpack_from("<%dH" % (rec_8bit_len // 2), frame)
                            rec_u16buff[start:stop] = words[6::num_ch]
                            rec_u16buffch2[start:stop] = words[7::num_ch]
                            rec_u16buffch3[start:stop] = words[4::num_ch]
                            packat_num += 1
                            receive_finish = 1
                        elif seq == count:
                            adc_state = 0
                        packat_data1 = status
                        link_ready = True
                        link_failures = 0
        except (OSError, ValueError, struct.error) as error:
            with link_lock:
                if link_ready:
                    link_epoch += 1
                link_ready = False
                link_failures += 1
                # No capture ID on the wire: never splice two TCP sessions.
                packat_num = 4096
                adc_state = motor_state = receive_finish = y_state = 0
            print("Ethernet retry", link_failures, error)
            # Try to deliver the off command immediately on the first failure.
            if link_failures > 1:
                time.sleep(LINK_RETRY_DELAY)


t1 = thread.Thread(target=thread1)
t2 = thread.Thread(target=thread2)

t1.start()
t2.start()

