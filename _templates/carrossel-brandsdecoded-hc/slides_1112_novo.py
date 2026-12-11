exec(open("head_1112.py").read())
T=8
CSS += """
.frame{position:absolute;border:3px solid var(--L);border-radius:26px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.55)}
.g3{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 16%,rgba(0,0,0,0) 55%,rgba(15,16,12,.88) 76%,rgba(15,16,12,.96) 100%)}
.frame img{width:100%;height:100%;object-fit:cover;display:block}
.wk{display:flex;gap:14px;margin-top:60px}
.wk div{flex:1;border-radius:16px;height:150px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;font-weight:800}
.wk .ok{background:var(--D);color:var(--L)}.wk .x{background:transparent;border:3px dashed var(--D);color:var(--D)}
.wk b{font-size:24px;letter-spacing:1px}.wk span{font-family:'Barlow Condensed';font-size:56px;line-height:1}
.wr span small{display:block;font-size:24px;color:#a3a39a;font-weight:500;margin-top:4px}
"""
S=[]
S.append(f"""<div class="s onph"><img class="fill" src="{imgs['capa']}" style="object-position:center top"><div class="g3"></div>{hd()}
<div class="ca"><div class="ch" style="font-size:98px">Perdeu um dia de treino<br><em>e já acha que estragou a semana?</em></div>
<div class="cs"><span>→</span> Não precisa ser assim</div></div>{dots(1)}</div>""")
S.append(f"""<div class="s onph"><img class="fill" src="{imgs['agenda']}" style="object-position:center center"><div class="g3"></div>{hd()}
<div class="bt"><div class="h">O trabalho atrasou<br><em>Apareceu um compromisso</em></div>
<div class="p">E você chegou em casa <strong>sem energia nenhuma pra&nbsp;treinar</strong></div></div>{dots(2)}</div>""")
S.append(f"""<div class="s onph"><img class="fill" src="{imgs['banco']}" style="object-position:center center"><div class="g3"></div>{hd()}
<div class="bt"><div class="h">"Agora já era<br><em>segunda eu recomeço"</em></div>
<div class="p">Um imprevisto vira <strong>uma semana inteira longe da&nbsp;rotina</strong></div></div>{dots(3)}</div>""")
S.append(f"""<div class="s lime">{hd()}<div style="position:absolute;top:170px;left:64px;right:64px">
<div class="h">Por que um dia diferente precisa virar uma semana perdida?</div>
<div class="wk"><div class="ok"><b>SEG</b><span>✓</span></div><div class="x"><b>TER</b><span>✕</span></div><div class="ok"><b>QUA</b><span>✓</span></div><div class="ok"><b>QUI</b><span>✓</span></div><div class="ok"><b>SEX</b><span>✓</span></div></div>
<div class="p" style="margin-top:50px">Um treino perdido no meio de cinco <strong>não apaga os outros&nbsp;quatro</strong></div></div>{dots(4)}</div>""")
S.append(f"""<div class="s light">{hd()}<div style="position:absolute;left:64px;right:64px;top:170px">
<div class="h">O plano precisa caber<br>na <em class="lm">semana real</em></div>
<div class="tb"><div class="th">Rotina perfeita</div><div class="th">Rotina possível</div>
<div class="cl">Exige todos os dias iguais</div><div class="cr">Considera prioridades e possibilidades</div>
<div class="cl">Um imprevisto quebra tudo</div><div class="cr">Um imprevisto vira ajuste</div>
<div class="cl">Recomeça toda segunda</div><div class="cr">Continua de onde parou</div></div></div>{dots(5)}</div>""")
S.append(f"""<div class="s dark">{hd()}<div style="position:absolute;left:64px;right:64px;top:170px">
<div class="tag">O que conta</div><div class="h">O que você conseguiu fazer<br><em>também precisa ser acompanhado</em></div>
<div class="win"><div class="wb"><i></i><i></i><i></i><span>semana.heychamp</span></div>
<div class="wr"><b>01</b><span>Quantos treinos saíram na semana<small>e não só os que faltaram</small></span></div>
<div class="wr"><b>02</b><span>O que mudou na rotina<small>horário, energia, compromisso</small></span></div>
<div class="wr"><b>03</b><span>Qual ajuste faz sentido agora<small>pra próxima semana continuar</small></span></div></div></div>{dots(6)}</div>""")
S.append(f"""<div class="s dark">{hd()}
<div class="frame" style="top:130px;left:50%;margin-left:-272px;width:544px;height:680px"><img src="{imgs['treino']}" style="object-position:center 30%"></div>
<div style="position:absolute;left:64px;right:64px;bottom:130px"><div class="h">Na HEYCHAMP o plano<br><em>considera a rotina do membro</em></div>
<div class="p">E é ajustado <strong>conforme o processo&nbsp;pede</strong></div></div>{dots(7)}</div>""")
S.append(f"""<div class="s light">{hd()}<div style="position:absolute;left:64px;right:64px;bottom:150px">
<div class="p" style="margin:0 0 40px">Você não precisa de uma semana perfeita</div>
<div class="h" style="font-size:84px">Precisa de uma estratégia<br><em class="bk">que consiga continuar</em></div>
<div class="cbox"><div class="t">A semana saiu do plano: <b>você adapta ou&nbsp;abandona?</b></div><div class="go">→</div></div></div>{dots(8)}</div>""")
html=f"<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'><style>{''.join(fonts)}{CSS}</style></head><body><div class='wrap'>{''.join(S)}</div></body></html>"
open("carrossel.html","w").write(html)
