from pathlib import Path
p=Path('/mnt/data/premium_edit/public/index.html')
s=p.read_text()
# Add refined SVG branch tiers before ornament balls
needle='<!-- ornament balls -->'
insert='''<!-- layered needle-rich boughs for a richer illustrated silhouette -->
<g class="tree-boughs" fill="none" stroke-linecap="round" stroke-linejoin="round">
 <path class="bough b1" d="M310 142 Q284 171 246 185 Q267 188 285 181 Q257 204 221 211 Q253 215 278 202 Q248 232 203 243 Q250 247 288 224 Q269 253 230 267 Q274 266 310 239 Q346 266 390 267 Q351 253 332 224 Q370 247 417 243 Q372 232 342 202 Q367 215 399 211 Q363 204 335 181 Q353 188 374 185 Q336 171 310 142Z" fill="#176b39" stroke="#4eaa5d" stroke-width="4"/>
 <path class="bough b2" d="M310 225 Q270 258 218 278 Q250 283 284 264 Q246 300 177 316 Q224 325 279 294 Q245 335 151 356 Q222 369 286 329 Q263 367 191 390 Q255 392 310 350 Q365 392 429 390 Q357 367 334 329 Q398 369 469 356 Q375 335 341 294 Q396 325 443 316 Q374 300 336 264 Q370 283 402 278 Q350 258 310 225Z" fill="#0f6032" stroke="#3f9b50" stroke-width="4"/>
 <path class="bough b3" d="M310 323 Q258 361 190 390 Q237 400 282 373 Q235 421 121 444 Q203 461 281 411 Q248 455 164 481 Q246 488 310 438 Q374 488 456 481 Q372 455 339 411 Q417 461 499 444 Q385 421 338 373 Q383 400 430 390 Q362 361 310 323Z" fill="#0b542d" stroke="#388b48" stroke-width="4"/>
 <path class="bough b4" d="M310 423 Q245 464 158 495 Q220 511 282 474 Q221 527 92 552 Q191 574 283 516 Q249 557 151 582 Q245 594 310 545 Q375 594 469 582 Q371 557 337 516 Q429 574 528 552 Q399 527 338 474 Q400 511 462 495 Q375 464 310 423Z" fill="#084927" stroke="#347e42" stroke-width="4"/>
 <g class="needle-lines" stroke="#8bd17c" stroke-width="2.2" opacity=".46">
  <path d="M310 153l-23 28-26 8m49-36 23 28 26 8M290 185l-32 25-36 8m88-33 32 25 36 8M276 225l-44 33-47 10m125-43 44 33 47 10M278 278l-49 36-58 8m139-44 49 36 58 8M270 331l-58 41-70 10m168-51 58 41 70 10M276 388l-62 42-83 14m179-56 62 42 83 14M278 449l-72 48-92 20m196-68 72 48 92 20M282 508l-80 42-86 14m194-56 80 42 86 14"/>
  <path d="M260 198l-27-2m127 2 27-2M238 253l-34-5m212 5 34-5M218 310l-37-3m258 3 37-3M194 371l-42-2m316 2 42-2M174 438l-43-4m358 4 43-4M151 508l-42-4m402 4 42-4"/>
 </g>
</g>
'''
if needle not in s: raise SystemExit('needle not found')
s=s.replace(needle,insert+needle,1)
# Add fonts
s=s.replace('family=Cormorant+Garamond:wght@400;500;600;700&family=Manrope:wght@300;400;500;600;700','family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,500;1,600&family=Manrope:wght@300;400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600')
# Premium finishing styles appended before close style
premium='''
/* Enchanted storybook finish: richer tree, elegant type, warm festive lighting */
:root{--pine:#164b31;--pine2:#071b14;--red:#a52c3d;--gold:#f5d990;--cream:#fff7e7}
body:before{background:radial-gradient(ellipse at 50% 12%,#a83b3d 0,#5a2029 24%,#174a32 59%,#06170f 100%)}
body:after{opacity:.42;background-image:radial-gradient(circle at 12% 22%,#ffe2a1 0 1px,transparent 2px),radial-gradient(circle at 88% 18%,#fff4d6 0 1px,transparent 2px),radial-gradient(circle at 80% 72%,#e85a61 0 2px,transparent 3px),radial-gradient(circle at 18% 78%,#e9c879 0 2px,transparent 3px);background-size:150px 170px,210px 200px,250px 230px,290px 270px}
.page{background:radial-gradient(ellipse at 50% 12%,rgba(191,62,56,.3),transparent 35%),radial-gradient(ellipse at 12% 86%,rgba(28,116,67,.3),transparent 40%),radial-gradient(ellipse at 90% 75%,rgba(169,40,54,.2),transparent 40%),linear-gradient(145deg,rgba(7,30,20,.15),rgba(5,18,13,.5))}
.hero-layout{max-width:1120px;grid-template-columns:minmax(280px,.9fr) minmax(390px,1.1fr);gap:26px}
.hero-copy{padding-left:30px}
.kicker{font-family:'Playfair Display',serif;font-size:12px;letter-spacing:.22em;text-transform:none;color:#f6dda0;text-shadow:0 2px 14px #f2c86b55}
h1,h2{font-family:'Playfair Display','Cormorant Garamond',serif;font-weight:500;letter-spacing:-.035em}
h1{font-size:clamp(58px,8vw,106px);line-height:.9;text-shadow:0 8px 35px #0009,0 0 25px #f1c86b18}
h2{font-size:clamp(42px,6vw,70px);line-height:1.02}
.gold{color:#ffe2a0;text-shadow:0 0 18px #ffd77a55,0 2px 12px #0007}
.hero-copy .introline{font-family:'Cormorant Garamond',serif;font-size:clamp(19px,2vw,24px);line-height:1.48;color:#fff0d5;max-width:420px;text-shadow:0 2px 12px #0008}
.hero-copy button{font-family:'Playfair Display',serif;font-size:13px;letter-spacing:.08em;text-transform:none;padding:16px 34px;background:linear-gradient(135deg,#fff0c6,#e7bd68 55%,#bd8535);border-color:#fff0c0}
.tree-stage{height:clamp(480px,72vh,680px);min-height:460px;background:radial-gradient(ellipse at 50% 60%,#ffd66c35 0,rgba(180,45,53,.18) 36%,transparent 70%)}
.tree-stage:before{bottom:3%;width:94%;height:16%;background:radial-gradient(ellipse,#f8d98a9c 0,rgba(209,155,67,.25) 35%,transparent 72%);filter:blur(18px)}
.tree-illustration{filter:drop-shadow(0 22px 22px #000a) drop-shadow(0 0 18px #f4d17a22)}
.tree-boughs{opacity:0;animation:treeAppear .7s cubic-bezier(.2,.8,.2,1) .32s forwards}
.tree-boughs .bough{filter:drop-shadow(0 3px 2px #001b0c88)}
.tree-boughs .needle-lines{filter:drop-shadow(0 1px 1px #00220d)}
.tree-decor circle{stroke:#fff1c7;stroke-opacity:.42;stroke-width:1.2;filter:drop-shadow(0 3px 3px #00140b)}
.tree-gifts rect{filter:drop-shadow(0 5px 4px #0008)}
.tree-caption{font-size:clamp(20px,2.2vw,27px);letter-spacing:.06em;color:#ffe6a9;text-shadow:0 2px 8px #000,0 0 18px #eac36a66}
.card{background:linear-gradient(145deg,rgba(25,73,49,.94),rgba(7,30,21,.96));border:1px solid #e8ca83a8;box-shadow:0 30px 100px #0009,inset 0 1px #fff2,inset 0 0 45px #f3d58b08}
.card:before{border-color:#e4c77b55}
.card h2{font-family:'Playfair Display',serif}
.card>p,.message p{font-family:'Cormorant Garamond',serif;font-size:19px;line-height:1.48;color:#fff0d8}
button{font-family:'Playfair Display',serif;font-size:12px;letter-spacing:.08em;text-transform:none}
.secondary{font-family:'Playfair Display',serif}
.top-garland{filter:drop-shadow(0 5px 10px #0009)}
.side-holly{filter:drop-shadow(0 8px 12px #0009) saturate(1.15)}
#p2 .letter-scene{background:radial-gradient(ellipse at 50% 48%,#ffd17a42,transparent 48%),linear-gradient(145deg,#721522,#bd303d 48%,#3b1019);box-shadow:inset 0 0 100px #18070c99,0 18px 55px #0005;border:1px solid #f3c97766}
#p2 .letter{background:linear-gradient(145deg,#fff9e9,#f2e2bf);border:1px solid #d4ad68;box-shadow:0 8px 24px #1c0809aa,inset 0 0 35px #d7b56b18}
#p2 .envelope.open .letter{background:linear-gradient(145deg,#fffaf0,#f0dfb9);box-shadow:0 25px 90px #000e,0 0 0 100vmax #10060bdc,inset 0 0 50px #d6b66e20}
#p2 .envelope.open .letter h2{font-family:'Playfair Display',serif;font-weight:600;color:#98283a}
#p2 .envelope.open .letter p{font-family:'Cormorant Garamond',serif;font-size:clamp(16px,1.55vw,19px);line-height:1.42;color:#59452c}
#p2 .envelope.open .letter .wish-end{font-family:'Playfair Display',serif;font-style:italic;font-size:clamp(21px,2.2vw,28px);color:#a52d3d}
#p2 .letter-close{font-family:Manrope,sans-serif;text-transform:none;letter-spacing:0}
.next-wish h3{font-family:'Playfair Display',serif;font-weight:500;color:#ffe4a7;font-size:clamp(25px,3vw,35px)}
.next-wish p{font-family:'Cormorant Garamond',serif;font-size:21px;line-height:1.48}
.footer,.hint{font-family:'Cormorant Garamond',serif;font-size:16px}
@media(max-width:760px){.hero-layout{grid-template-columns:1fr;gap:0}.hero-copy{padding:0 8px}.hero-copy .introline{font-size:19px}.tree-stage{height:clamp(350px,50vh,470px);min-height:350px}.tree-caption{font-size:18px}.card>p{font-size:17px}#p2 .envelope.open .letter p{font-size:15px}}
@media(prefers-reduced-motion:reduce){.tree-boughs{animation:none!important;opacity:1!important}}
'''
s=s.replace('</style></head>',premium+'\n</style></head>',1)
p.write_text(s)
