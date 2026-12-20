# 読み

- 暗号文：`data/ciphertext.txt`（受信紙の 195群・974字。`?` は読めない字）。
- 鍵：21列の送出順 `4,15,7,16,18,10,8,11,1,5,13,9,12,2,6,14,17,19,0,3,20`（`data/key.json`）。表示 64999 の下3桁 999 が字数で、受信紙にない5群25字は群112のあとに入る。
- 平文はロシア語のラテン翻字。同じ通信の既解読の電報と同じ規則：w＝ю、q＝ь/ъ、j＝ж、c＝ц、y＝ы、ch＝ч、sh＝ш、sc＝щ、ia＝я、x＝語の区切り（固有名詞の前後に多い）。

## 1. 解読（999字、手を加えていない）
`.` は受信紙にない25字と、読めない字。

```
  0 prod.pmerapi.tqpiatqtristopxpilsu.skiixbezsomneniiapls.cipia
 60 lqmonsotkazalsi.otsvoihrateinovseobs.eejelanicmirapolitio.es
120 kanaizoli.ovannost.nedaotemuvozmojnosti.etolqkovovnenoivnutr
180 .steanyotkaytqsvowpro.rammuiujezastavilieg.pircitipobvleiani
240 enr.okihnapadokbrugihper.zivvoproscorusskoipoliteeevdefenzrv
300 ochemsvuditelqstwuettoevseisootvelstvuwsceiprcssystopxpilsud
360 ski.xnadeetsiabesspornopere.itritwvecduscemvsehvsomchisleuso
420 wznycdorjavyuofaktichcskizaklwchenieokonchatelqnsgomuradoljn
480 obudetcscesuscestvennouhndshitqegopolojeniestopiicheznutposl
540 eanieodtatkiburgfridemasoshoronynacionaldemokrapoostopsudqby
600 yverhneisileriixbndutokonchatelqnoreshensnepozpepervoipolovi
660 nyfevralianawiazannoejexrmglieixpostanovleniesooznikovreshit
720 qvoprososunmaisposobahplatejagernanskoikont.iduciitelqkoposl
780 esit.zskogop.ebiscitaiavl.aiasgpopytkovzainter.dovatqxfranci
840 wxvosta.l.niixsileziixzaxger.amieixobostriaetsile.skqwproblc
900 muprichams.vcrshemloisklwchemoc.tobyxpolqshaxmeotvet.la.oilo
960 wmablagopriia.noareshemrestopxprod.tedx
```

## 2. 復元（113字を直した版）
直した字は `data/restorations.tsv` に全部ある。種類は3つ：
- supplied（補い、31字）：受信紙にない字・読めない字の位置に、文脈から字を入れた。
- near（近い取り違え、54字）：国際モールス符号で1要素違い（m −− と n −·、d −·· と s ··· など）か、タイプの字形が似た組（m/n、v/w、c/e、i/l など）。
- far（遠い取り違え、28字）：それ以外。どの読みにも復元側の字が見えなかったので、受信紙そのものの乱れとして扱う。

```
  0 prodnomerapiatqpiatqtristopxpilsudskiixbezsomneniiaprincipia
 60 lqnoonotkazalsiaotsvoihzateinovseobsceejelaniemirapolitiches
120 kaiaizolirovannostqnedaotemuvozmojnostinetolqkovovnenoivnutr
180 istranyotkrytqsvowprogrammuiujezastaviliegopereitipodvliiani
240 emrezkihnapadokdrugihpartiivvoproseorusskoipolitikevdefenziv
300 ochemsvidetelqstvuettonvseisootvetstvuwsceipressystopxpilsud
360 skiixnadeetsiabesspornoperehitritqvbuduscemvsehvtomchisleiso
420 wznyederjavynofakticheskizaklwchenieokonchatelqnogomiradoljn
480 obudetescesuscestvennouhudshitqegopolojeniestopischeznutposl
540 ednieostatkiburgfridenasostoronynacionaldemokratovstopsudqby
600 yverhneisileziixbudutokonchatelqnoreshenynepozjepervoipolovi
660 nyfevralianaviazannoejexanglieixpostanovleniesowznikovreshit
720 qvoprososummeisposobahplatejagermanskoikontribuciitolqkoposl
780 esilezskogoplebiscitaiavliaiasqpopytkoizainteresovatqxfranci
840 wxvostavleniixsileziixzaxgermanieixobostriaetsilezskuwproble
900 muprichemsovershennoisklwchenochtobyxpolqshaxneotvetila.oilo
960 wneblagopriiatnoaresheniestopxprodsledx
```

分かち書き（`data/words.txt`。`x` は区切り、`?` で始まるものは読めていない所）：

```
prod nomera piatq piatq tri stop x pilsudskii x bez somneniia principialqno on otkazalsia
ot svoih zatei no vseobscee jelanie mira politicheskaia izolirovannostq nedaot emu
vozmojnosti ne tolqko vovne no i vnutri strany otkrytq svow programmu i uje zastavili ego
pereiti pod vliianiem rezkih napadok drugih partii v voprose o russkoi politike v defenziv
o chem svidetelqstvuet ton vsei sootvetstvuwscei pressy stop x pilsudskii x nadeetsia
bessporno perehitritq v buduscem vseh v tom chisle i sowznye derjavy no fakticheski
zaklwchenie okonchatelqnogo mira doljno budet esce suscestvenno uhudshitq ego polojenie
stop ischeznut poslednie ostatki burgfridena so storony nacionaldemokratov stop sudqby ?y
verhnei silezii x budut okonchatelqno resheny ne pozje pervoi poloviny fevralia
naviazannoe je x angliei x postanovlenie sowznikov reshitq vopros o summe i sposobah
plateja germanskoi kontribucii tolqko posle silezskogo plebiscita iavliaiasq popytkoi
zainteresovatq x franciw x v ostavlenii x silezii x za x germaniei x obostriaet silezskuw
problemu prichem sovershenno isklwcheno chtoby x polqsha x ne otvetila ?.oilow
neblagopriiatno a reshenie stop x prod sled x
```

## 3. ロシア語の読み
[ ] は補った字、[?] は説明できない字、[……] は未読。句読点は読み手が入れた。

> прод[олжение] номера 553. stop. Пилсудский, без сомнения, принципиально он отказался от своих затей, но всеобщее желание мира, политическая изолированность не даёт (в тексте daot) ему возможности не только вовне, но и внутри страны открыть свою программу, и уже заставили его перейти под влиянием резких нападок других партий в вопросе о русской политике в дефензив[у], о чем свидетельствует тон всей соответствующей прессы. stop.
>
> Пилсудский надеется бесспорно перехитрить в будущем всех, в том числе и союзные державы, но фактически заключение окончательного мира должно будет еще существенно ухудшить его положение. stop. Исчезнут последние остатки бургфридена со стороны национал-демократов. stop.
>
> Судьбы [?] Верхней Силезии будут окончательно решены не позже первой половины февраля; навязанное же Англией постановление союзников решить вопрос о сумме и способах платежа германской контрибуции только после силезского плебисцита, являясь попыткой заинтересовать Францию в оставлении Силезии за Германией, обостряет силезскую проблему, причем совершенно исключено, чтобы Польша не ответила [……] неблагоприятно, а (или неблагоприятное) решение. stop. Прод[олжение] след[ует].

## 4. 日本語の大意
（553号の続き）ピウスツキは原則として自分の企てを捨てたに違いないが、全般の平和への願いと政治的孤立のため、国外でも国内でも自分の計画を打ち出すことができず、ロシア政策をめぐる他党の激しい攻撃を受けて、すでに守勢に回らされている。関係する新聞の論調全体がそれを示している。

ピウスツキは将来、連合国も含めて皆を出し抜けると確信しているが、実際には最終的な講和の締結は彼の立場をさらに著しく悪くするはずだ。国民民主党の側のブルクフリーデン（政争休止）の名残も消えるだろう。

上シレジアの運命は遅くとも2月前半までに最終的に決まる。他方、イギリスが押しつけた「ドイツの賠償の額と支払方法はシレジアの住民投票の後に決める」という連合国の決定は、シレジアをドイツに残すことにフランスの関心を引こうとする試みであり、シレジア問題を先鋭化させる。ポーランドが［……］不利な決定に応じないことは、まったくあり得ない（この節の否定の向きは未確定）。続く。

## 5. 未読・未確定
`docs/OPEN.md`。
