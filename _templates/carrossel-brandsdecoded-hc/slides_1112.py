exec(open("head_1112.py").read())
CSS += """
.frame{position:absolute;border:3px solid var(--L);border-radius:26px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.55)}
.g3{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 16%,rgba(0,0,0,0) 55%,rgba(15,16,12,.88) 76%,rgba(15,16,12,.96) 100%)}
.frame img{width:100%;height:100%;object-fit:cover;display:block}
"""
S=[]
S.append(f"""<div class="s onph"><img class="fill" src="{imgs['capa']}" style="object-position:center top"><div class="g3"></div>{hd()}
<div class="ca"><div class="ch" style="font-size:104px">Talvez você não precise<br><em>de mais disciplina</em></div>
<div class="cs"><span>→</span> O problema pode ser outro</div></div>{dots(1)}</div>""")
S.append(f"""<div class="s onph"><img class="fill" src="{imgs['agenda']}" style="object-position:center center"><div class="g3"></div>{hd()}
<div class="bt"><div class="h">Você começa a semana<br><em>com tudo planejado</em></div>
<div class="p">Segunda: treino às 6h, marmita pronta, cinco dias de academia. <strong>Quinta: reunião estourou, filho doente, treino&nbsp;perdido</strong></div></div>{dots(2)}</div>""")
S.append(f"""<div class="s onph"><img class="fill" src="{imgs['banco']}" style="object-position:center center"><div class="g3"></div>{hd()}
<div class="bt"><div class="h">E a culpa<br><em>cai em você</em></div>
<div class="p">A conclusão é sempre a mesma: falta força de vontade. <strong>Quase nunca é&nbsp;isso</strong></div></div>{dots(3)}</div>""")
S.append(f"""<div class="s lime">{hd()}<div style="position:absolute;top:150px;left:64px;right:64px">
<div class="h">O plano não cabia<br>na semana</div>
<div class="p">Treino de cinco dias pra quem tem três livres quebra na primeira semana corrida. <strong>Aí parece falta de&nbsp;vontade</strong></div>
<div class="chart"><div class="bar"><div class="v">5 dias</div><div class="b" style="height:330px;background:rgba(15,16,12,.2);border:3px dashed var(--D)"></div><div class="l">o que o plano pedia</div></div>
<div class="bar"><div class="v">3 dias</div><div class="b" style="height:200px;background:var(--D)"></div><div class="l">o que a semana tinha</div></div></div></div>{dots(4)}</div>""")
S.append(f"""<div class="s dark">{hd()}<div style="position:absolute;left:64px;right:64px;top:170px">
<div class="tag">Antes de se cobrar</div><div class="h">Responde essas<br><em>três perguntas</em></div>
<div class="win"><div class="wb"><i></i><i></i><i></i><span>semana-real.heychamp</span></div>
<div class="wr"><b>01</b><span>Quantos dias você treina de verdade, mesmo na semana ruim?</span></div>
<div class="wr"><b>02</b><span>Qual horário sobra quando o dia aperta?</span></div>
<div class="wr"><b>03</b><span>O que entra quando falta um treino?</span></div></div></div>{dots(5)}</div>""")
S.append(f"""<div class="s dark">{hd()}
<div class="frame" style="top:130px;left:50%;margin-left:-272px;width:544px;height:680px"><img src="{imgs['treino']}" style="object-position:center 30%"></div>
<div style="position:absolute;left:64px;right:64px;bottom:130px"><div class="h">Constância vem<br><em>do plano certo</em></div>
<div class="p">Quando o treino cabe na semana que você tem, <strong>você para de recomeçar toda&nbsp;segunda</strong></div></div>{dots(6)}</div>""")
S.append(f"""<div class="s light">{hd()}<div style="position:absolute;left:64px;right:64px;bottom:150px">
<div class="p" style="margin:0 0 40px">O plano começa pelos dias que você tem de verdade. <strong>Não pelos que você gostaria de&nbsp;ter</strong></div>
<div class="h" style="font-size:92px">Manda pra quem<br><em class="bk">vive recomeçando</em></div>
<div class="cbox"><div class="t">Envia pra <b>amiga que recomeça</b> toda&nbsp;segunda</div><div class="go">→</div></div></div>{dots(7)}</div>""")
html=f"<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'><style>{''.join(fonts)}{CSS}</style></head><body><div class='wrap'>{''.join(S)}</div></body></html>"
open("carrossel.html","w").write(html)
