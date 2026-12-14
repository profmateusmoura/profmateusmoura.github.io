# Aula 38: Arquitetura Integrada: FSM, PID e Watchdog ( WDT )
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC, PWM, I2C, WDT
import ssd1306
import time, math, json

# Entradas
adc_sp  = ADC(Pin(34))
adc_ntc = ADC(Pin(35))
adc_sp.atten(ADC.ATTN_11DB)
adc_sp.width(ADC.WIDTH_12BIT)
adc_ntc.atten(ADC.ATTN_11DB)
adc_ntc.width(ADC.WIDTH_12BIT)

sw_emg  = Pin(18, Pin.IN, Pin.PULL_UP)
btn_cmd = Pin(19, Pin.IN, Pin.PULL_UP)

# Saidas e IHM
aquecedor = PWM(Pin(25), freq=1000, duty_u16=0)
led_alm   = Pin(26, Pin.OUT, value=0)
i2c  = I2C(0, scl=Pin(22), sda=Pin(21), freq=400000)
if 0x3C not in i2c.scan():
    raise OSError("OLED 0x3C ausente: confira SDA, SCL e alimentacao")
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

# Estados FSM
REPOUSO      = "REPOUSO"
CONTROLE_PID = "CONTROLE_PID"
EMERGENCIA   = "EMERGENCIA"
estado = REPOUSO

# PID
KP, KI, KD = 10.0, 1.5, 2.0
DT = 0.25
I_MAX = 50.0
termo_i = 0.0
erro_ant = 0.0
u_pct = 0.0

def ler_ntc_c():
    vout = adc_ntc.read_uv() / 1_000_000
    if vout <= 0.01 or vout >= 3.29:
        return None
    r_ntc = 10000.0 * (vout / (3.3 - vout))
    inv_t = (1.0 / 298.15) + (math.log(r_ntc / 10000.0) / 3950)
    return (1.0 / inv_t) - 273.15

def ler_sp_c():
    return 20.0 + (adc_sp.read() * 40.0) / 4095

def ir_para(novo):
    global estado, termo_i, erro_ant, u_pct
    if novo != estado:
        print(f"[FSM] {estado} -> {novo}")
        estado = novo
        if estado != CONTROLE_PID:
            termo_i = 0.0
            erro_ant = 0.0
            u_pct = 0.0
            aquecedor.duty_u16(0)

def atualizar_oled(sp, pv, pwm):
    oled.fill(0)
    oled.text(estado[:16], 0, 0)
    oled.text(f"SP:  {sp:5.1f} C", 0, 16)
    pv_txt = f"{pv:5.1f} C" if pv is not None else "FALHA"
    oled.text(f"PV:  {pv_txt}", 0, 32)
    oled.text(f"PWM: {pwm:5.1f} %", 0, 48)
    oled.show()

# Arma o Watchdog apos 2s de seguranca
time.sleep(2)
wdt = WDT(timeout=8000)

t_pid  = time.ticks_ms()
t_oled = time.ticks_ms()
t_json = time.ticks_ms()
ant_cmd = 1
sp_atual = ler_sp_c()
pv_atual = ler_ntc_c()

print("Planta integrada iniciada com WDT (8000 ms).")

while True:
    agora = time.ticks_ms()

    emerg = (sw_emg.value() == 0)
    cmd_val = btn_cmd.value()
    clique_cmd = (cmd_val == 0 and ant_cmd == 1)
    ant_cmd = cmd_val

    # Prioridade de seguranca
    if emerg and estado != EMERGENCIA:
        ir_para(EMERGENCIA)

    # Transicoes de estado
    if estado == EMERGENCIA:
        led_alm.value(1)
        if not emerg and clique_cmd:
            ir_para(REPOUSO)
    elif estado == REPOUSO:
        led_alm.value(0)
        if clique_cmd:
            ir_para(CONTROLE_PID)
    elif estado == CONTROLE_PID:
        led_alm.value(0)

    # Tarefa 1: Malha PID a cada 250 ms
    if time.ticks_diff(agora, t_pid) >= 250:
        dt_s = time.ticks_diff(agora, t_pid) / 1000.0
        t_pid = agora
        sp_atual = ler_sp_c()
        pv_atual = ler_ntc_c()

        if estado == CONTROLE_PID:
            if pv_atual is None:
                ir_para(EMERGENCIA)
            else:
                erro = sp_atual - pv_atual
                p = KP * erro
                termo_i = max(-I_MAX, min(I_MAX, termo_i + KI * erro * dt_s))
                d = KD * ((erro - erro_ant) / dt_s)
                erro_ant = erro
                u_pct = max(0.0, min(100.0, p + termo_i + d))
                aquecedor.duty_u16(int((u_pct / 100.0) * 65535))

    # Tarefa 2: IHM OLED a cada 500 ms
    if time.ticks_diff(agora, t_oled) >= 500:
        t_oled = agora
        atualizar_oled(sp_atual, pv_atual, u_pct)

    # Tarefa 3: Telemetria JSON a cada 1000 ms
    if time.ticks_diff(agora, t_json) >= 1000:
        t_json = agora
        pacote = {
            "estado": estado,
            "sp": round(sp_atual, 1),
            "pv": round(pv_atual, 1) if pv_atual is not None else None,
            "pwm_pct": round(u_pct, 1)
        }
        print(json.dumps(pacote))

    wdt.feed()  # Apos concluir as tarefas; nao certifica a seguranca da planta
