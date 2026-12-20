# Reading

- Ciphertext: `data/ciphertext.txt` (the 195 received groups, 974 letters; `?` = unread letter).
- Key: sending order of the 21 columns `4,15,7,16,18,10,8,11,1,5,13,9,12,2,6,14,17,19,0,3,20` (`data/key.json`). The last three digits of the indicator 64999 give the length, 999; the five groups (25 letters) missing from the reception belong after group 112.
- The plaintext is Russian in Latin transliteration, with the same conventions as the already-read telegrams of this traffic: w = ю, q = ь/ъ, j = ж, c = ц, y = ы, ch = ч, sh = ш, sc = щ, ia = я, x = word separator (mostly around proper names).

## 1. Decryption (999 letters, unedited)
`.` marks the 25 letters missing from the reception and unread letters.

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

## 2. Restored text (113 letters changed)
Every change is listed in `data/restorations.tsv`. Three kinds:
- supplied (31): a letter put in from context where the reception has none or it is unread.
- near (54): a confusion one element apart in international Morse (m −− / n −·, d −·· / s ···, …) or between similar typed shapes (m/n, v/w, c/e, i/l, …).
- far (28): any other change. None of the readings shows the restored letter, so these are treated as errors on the reception itself.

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

Word division (`data/words.txt`; `x` = separator, tokens starting with `?` are unread):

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

## 3. Russian reading
[ ] = supplied letters, [?] = an unexplained letter, [……] = unread. Punctuation is the reader's.

> прод[олжение] номера 553. stop. Пилсудский, без сомнения, принципиально он отказался от своих затей, но всеобщее желание мира, политическая изолированность не даёт (в тексте daot) ему возможности не только вовне, но и внутри страны открыть свою программу, и уже заставили его перейти под влиянием резких нападок других партий в вопросе о русской политике в дефензив[у], о чем свидетельствует тон всей соответствующей прессы. stop.
>
> Пилсудский надеется бесспорно перехитрить в будущем всех, в том числе и союзные державы, но фактически заключение окончательного мира должно будет еще существенно ухудшить его положение. stop. Исчезнут последние остатки бургфридена со стороны национал-демократов. stop.
>
> Судьбы [?] Верхней Силезии будут окончательно решены не позже первой половины февраля; навязанное же Англией постановление союзников решить вопрос о сумме и способах платежа германской контрибуции только после силезского плебисцита, являясь попыткой заинтересовать Францию в оставлении Силезии за Германией, обостряет силезскую проблему, причем совершенно исключено, чтобы Польша не ответила [……] неблагоприятно, а (или неблагоприятное) решение. stop. Прод[олжение] след[ует].

## 4. English translation
(Continuation of number 553.) Piłsudski has no doubt given up his designs in principle, but the general desire for peace and his political isolation do not allow him to bring out his programme either abroad or at home, and, under sharp attacks from the other parties on the question of Russian policy, they have already forced him onto the defensive, as the tone of the whole press concerned shows.

Piłsudski is certainly hoping to outwit everyone in future, the Allied powers included, but in fact the conclusion of a final peace is bound to worsen his position considerably further. The last remnants of the Burgfrieden on the part of the National Democrats will disappear.

The fate of Upper Silesia will be finally decided no later than the first half of February. The Allied decision imposed by England, to settle the sum and the methods of payment of the German reparations only after the Silesian plebiscite, being an attempt to interest France in leaving Silesia to Germany, sharpens the Silesian problem; it is quite out of the question that Poland will not respond [……] unfavourable decision (the direction of the negation in this sentence is not settled). To be continued.

## 5. Unread and uncertain
`docs/OPEN.en.md`.
