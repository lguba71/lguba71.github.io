---
layout: post
title: "Konstrukciók újra hasznosítása Autodesk Inventorban – egy másik munkafolyamat"
description: "Fokozatos konstrukció-újrahasznosítás Autodesk Inventorban saját iLogic-segédprogramokkal."
lang: hu
permalink: /hu/jegyzetek/konstrukciok-ujrahasznositasa-autodesk-inventorban/
categories: [Magyar szakmai jegyzetek]
tags: [Autodesk Inventor, iLogic, CAD, konstrukció, újrahasznosítás, gyártástámogatás]
comments: false
toc: true
date: 2026-12-09 17:00:00 +0100
---

*Miért készítek először másolatot a főösszeállításról, és miért csak utána döntöm el, mely komponenseket kell különválasztani?*

Egy új célgép vagy munkaállomás tervezésekor ritkán indulunk teljesen a nulláról. Egy korábbi konstrukcióban már lehetnek jól bevált mechanikai megoldások, szerelési egységek, hajtások, készülékek és szabványos alkatrészek. Ezek ismételt felhasználása jelentősen csökkentheti a tervezésre fordított idő. A kihívás sokszor nem az, hogy hogyan másoljunk le egy meglévő összeállítást. Hanem az, hogy

*Mikor és milyen mértékben válasszuk külön az új konstrukciót az eredetitől.*

Egy új gép fejlesztésének a kezdetén nem feltétlenül tudjuk pontosan, mely alkatrészek maradhatnak változatlanok, és melyeket kell majd módosítani. Az Autodesk Inventor ehhez több fájlkezelési és másolási lehetőséget biztosít, köztük a Design Assistant vagy a Vault Copy Design eszköze.

Én azonban a saját munkám során más megközelítést részesítek előnyben. Először létrehozom a főösszeállítás másolatát. Ezután a tervezés előrehaladtával, fokozatosan döntöm el, mely komponensekből kell önálló verziót létrehozni, és melyek maradhatnak közösek az eredeti konstrukcióval. Ehhez három egyszerű, saját fejlesztésű iLogic-segédprogramot használok:

- SimpleSaveAsDesign

- SimpleCopyDesign

- SimpleReplaceDesign

## Miért érdemes meglévő konstrukcióból kiindulni?

Egy már működő gép vagy részegység értéke nem csak az alkatrészek geometriájában van. A konstrukció mögött korábbi mérnöki döntések, gyártási tapasztalatok, szerelési megoldások, tűrésvizsgálatok és üzemeltetési visszajelzések is állhatnak.

Ha egy új termékváltozathoz készítünk szerelőállomást, nem biztos, hogy minden mechanikai egységet újra kell tervezni. Lehetséges, hogy a gépváz megfelelő, a hajtás változatlanul felhasználható, és csak a munkadarab-megfogást, néhány pozicionáló vagy a megfogó elemet kell módosítani. A meglévő konstrukció újra hasznosítása ilyen esetben műszakilag és gazdaságilag is indokolt lehet.

Ehhez azonban fontos, hogy az új konstrukció módosításai ne változtassák meg véletlenül a korábban elkészült gép dokumentációját.

## Az első döntés: mit másoljunk és mit tartsunk meg?

Az Inventor és a Vault lehetővé teszi, hogy egy meglévő konstrukció fájljaival különböző műveleteket hajtsunk végre. Például meghatározhatjuk, hogy mely fájlokat szeretnénk másolni, újra felhasználni, lecserélni vagy kizárni a másolási folyamatból. Ez különösen hasznos olyan környezetben, ahol a fájlok és a kapcsolódó dokumentációk kezelését már a projektindításkor pontosan meg lehet határozni.

Számomra azonban ez a döntési sorrend nem minden esetben ideális.

Egy új konstrukció kezdetén gyakran még nem tudom biztosan, hogy mely alkatrészeket kell módosítani. Lehet, hogy a koncepciótervezés során derül ki egy új csatlakozási méret. Lehet, hogy a megfogó módosítása miatt változtatni kell egy tartóelemen. Az is előfordulhat, hogy egy eredetileg módosításra tervezett részegység végül változatlanul felhasználható. Ilyenkor célszerűbbnek tartom, ha nem kell minden másolási döntést előre meghoznom.

**Először létrehozom az új összeállítást, majd a konstrukció fejlődésével együtt alakítom ki a különálló komponenseket.**

Ez nem feltétlenül gyorsabb minden helyzetben, de jobban illeszkedik ahhoz a tervezési folyamathoz, amelyben a módosítások pontos köre fokozatosan válik ismertté.

## Első lépés: a főösszeállítás másolása

Erre a feladatra készítettem a **SimpleSaveAsDesign** nevű iLogic-segédprogramot. A program egy meglévő, kiinduló Inventor összeállításról készít új .iam fájlt. Az új fájl az aktív Inventor-projekt .ipj fájljának mappájába kerül. A program alapértelmezett fájlnevet ajánl fel, ami a projekt fájl neve. Ami szükség esetén módosítható is. Ha a kiinduló összeállításhoz azonos nevű rajz is tartozik, azt is lemásolja. Az új rajz közvetlen modellhivatkozásait az új főösszeállításra állítja. Ha nincs kapcsolódó rajz, a felhasználó eldöntheti, hogy folytatja-e a műveletet csak az összeállítás másolásával. A legfontosabb tulajdonsága azonban nem maga a fájlmásolás.

*Az új összeállítás kezdetben ugyanazokra a komponensfájlokra hivatkozik, mint az eredeti.*

Ez tudatos döntés. Az új konstrukció már rendelkezik saját főösszeállítás-fájllal, de a még nem módosított alkatrészeket nem kell feleslegesen duplikálni. A módszernek természetesen van kockázata is. Amíg a két összeállítás közös komponensfájlokat használ, azok módosítása mindkét konstrukcióra hatással lehet. Ezért egy módosítandó alkatrészről előbb új másolatot kell készíteni, és csak azután szabad megváltoztatni.

<div class="case-gallery">

  <figure class="case-gallery-item">
    <div class="case-gallery-frame">
      <img src="/hu/eszkozok/kepek/jegyzetek/inventor-konstrukcio-ujrahasznositas/_simplesaveasdesign-01-uj-osszeallitas-neve.png" alt="Új főösszeállítás nevének megadása a SimpleSaveAsDesign programban." width="922" height="675" loading="lazy">
    </div>
    <figcaption>Új főösszeállítás nevének megadása a SimpleSaveAsDesign programban.</figcaption>
  </figure>

  <figure class="case-gallery-item">
    <div class="case-gallery-frame">
      <img src="/hu/eszkozok/kepek/jegyzetek/inventor-konstrukcio-ujrahasznositas/_simplesaveasdesign-02-sikeres-masolas.png" alt="A főösszeállítás és a kapcsolódó rajz másolásának visszaigazolása." width="921" height="675" loading="lazy">
    </div>
    <figcaption>A főösszeállítás és a kapcsolódó rajz másolásának visszaigazolása.</figcaption>
  </figure>

  <figure class="case-gallery-item">
    <div class="case-gallery-frame">
      <img src="/hu/eszkozok/kepek/jegyzetek/inventor-konstrukcio-ujrahasznositas/_simplesaveasdesign-03-rajzreferencia.png" alt="A másolt rajz modellreferenciájának ellenőrzése Inventorban." width="920" height="675" loading="lazy">
    </div>
    <figcaption>A másolt rajz modellreferenciájának ellenőrzése Inventorban.</figcaption>
  </figure>

</div>

## Második lépés: a módosítandó komponens kiválasztása

Amikor a tervezés során kiderül, hogy egy alkatrészt módosítani kell, a **SimpleCopyDesign** alkalmazást használom. Ez egy összeállításból indítható iLogic-segédprogram. A működése a következő:

1.  Kiválasztom a módosítandó alkatrészt vagy részösszeállítást.

2.  Megadom az új komponens fájlnevét.

3.  A program másolatot készít a modellről, és ha van hozzákapcsolódó rajz, akkor arról is.

4.  Az új rajz hivatkozását az új modellre állítja.

5.  Az összeállításban csak a kiválasztott komponenst cseréli az új változatra.

Ezzel a módosítandó komponens önálló fájllá válik. A régi alkatrész továbbra is rendelkezésre áll az eredeti konstrukció számára. Az új változaton pedig már úgy dolgozhatok, hogy a módosításai nem hatnak vissza az eredeti alkatrészre. A folyamat egyik előnye, hogy a komponens másolása és az összeállítás béli cseréje egy műveletsorban történik.

Ugyanakkor a program nem végez teljes, rekurzív összeállítás-másolást. Ha egy részösszeállítást másolok, annak belső komponensei továbbra is az eredeti részösszeállítás komponensei maradnak. Ezeket szükség esetén külön kell kezelni. A művelet után a főösszeállítás mentése és a fájlhivatkozások ellenőrzése szintén fontos.

<div class="case-gallery">

  <figure class="case-gallery-item">
    <div class="case-gallery-frame">
      <img src="/hu/eszkozok/kepek/jegyzetek/inventor-konstrukcio-ujrahasznositas/_simplecopydesign-01-uj-komponensnev.png" alt="Az új komponens fájlnevének megadása." width="919" height="675" loading="lazy">
    </div>
    <figcaption>Az új komponens fájlnevének megadása.</figcaption>
  </figure>

  <figure class="case-gallery-item">
    <div class="case-gallery-frame">
      <img src="/hu/eszkozok/kepek/jegyzetek/inventor-konstrukcio-ujrahasznositas/_simplecopydesign-02-masolas-eredmeny.png" alt="A másolt modell és rajz fájlútvonalainak visszaigazolása." width="925" height="675" loading="lazy">
    </div>
    <figcaption>A másolt modell és rajz fájlútvonalainak visszaigazolása.</figcaption>
  </figure>

  <figure class="case-gallery-item">
    <div class="case-gallery-frame">
      <img src="/hu/eszkozok/kepek/jegyzetek/inventor-konstrukcio-ujrahasznositas/_simplecopydesign-03-uj-komponens-osszeallitas.png" alt="A különválasztott komponens az Inventor-összeállításban." width="925" height="675" loading="lazy">
    </div>
    <figcaption>A különválasztott komponens az Inventor-összeállításban.</figcaption>
  </figure>

</div>

## Harmadik lépés: a további komponens-előfordulások cseréje

Ha egy alkatrész több helyen is előfordulhat ugyanabban a fő- vagy részösszeállításban, például egy szerelőállomásban több azonos pozicionáló elem, tartó vagy mechanikai egység is szerepel, akkor a SimpleCopyDesign segítségével már létrehoztam az új alkatrészt, de az összeállítás többi előfordulása még a régi fájlra hivatkozik. Ilyenkor használható a **SimpleReplaceDesign**.

A programban kiválasztom a lecserélendő komponens, majd azt, amelyet a helyette szeretnék használni. A csere a fő- vagy részösszeállításon belül történik. Itt már nem keletkezik új fájl, és természetesen a komponens sem kerül át az új projektbe. A cél az, hogy az eredeti beépítési helyzetben az új komponens szerepeljen.

Fontos azonban, hogy a csere és a beépítési kapcsolatok épsége nem biztos, hogy megmarad. A módosított alkatrész eltérő geometriája miatt például egy szerelési kényszer érvénytelenné válhat. Ezért a **SimpleReplaceDesign** ellenőrzi a csere minőségét és a kapcsolódó beépítési kényszerek állapotát, szükség esetén figyelmeztetést ad. A hibás kényszereket azonban nem javítja automatikusan.

A jelenlegi v1.0.0 változat egyetlen közvetlenül elhelyezett komponens-előfordulást kezel műveletenként. Nem végez automatikus tömeges cserét, és nem támogatja tetszőleges mélységű részösszeállítások belső komponenseinek közvetlen kiválasztását.

<div class="case-gallery">

  <figure class="case-gallery-item">
    <div class="case-gallery-frame">
      <img src="/hu/eszkozok/kepek/jegyzetek/inventor-konstrukcio-ujrahasznositas/_simplereplacedesign-01-cserelendo-komponens.png" alt="A cserélendő komponens-előfordulás kijelölése." width="922" height="675" loading="lazy">
    </div>
    <figcaption>A cserélendő komponens-előfordulás kijelölése.</figcaption>
  </figure>

  <figure class="case-gallery-item">
    <div class="case-gallery-frame">
      <img src="/hu/eszkozok/kepek/jegyzetek/inventor-konstrukcio-ujrahasznositas/_simplereplacedesign-02-cserekomponens.png" alt="A helyettesítő komponens kiválasztása a SimpleReplaceDesign ablakban." width="921" height="675" loading="lazy">
    </div>
    <figcaption>A helyettesítő komponens kiválasztása a SimpleReplaceDesign ablakban.</figcaption>
  </figure>

  <figure class="case-gallery-item">
    <div class="case-gallery-frame">
      <img src="/hu/eszkozok/kepek/jegyzetek/inventor-konstrukcio-ujrahasznositas/_simplereplacedesign-03-csere-utani-allapot.png" alt="Az összeállítás állapota a komponenscsere után." width="922" height="675" loading="lazy">
    </div>
    <figcaption>Az összeállítás állapota a komponenscsere után.</figcaption>
  </figure>

</div>

Ez a munkafolyamat tehát célzott, ellenőrzött komponenscserére épül.

## Egy gyakorlati példa: új munkadarabhoz egy új szerelőállomás szükséges

Tegyük fel, hogy egy korábban megtervezett szerelőállomást szeretnénk az új termékváltozathoz felhasználni.

Az eredeti összeállítás többek között tartalmaz például:

- gépvázat,

- lineáris mozgatóegységet,

- munkadarab-befogókat,

- pozicionáló elemeket,

- szerelési segédeket.

Az új termékváltozat méretei részben eltérnek a korábbitól. A gépváz és a lineáris mozgatóegység várhatóan változatlanul használható, de a befogók és egyes pozicionáló elemek módosításra szorulhatnak.

### Hagyományos másolási megközelítés

A másolás előkészítésekor megpróbáljuk meghatározni, mely fájlokból készüljön új változat, és melyek maradjanak közösek. Ha ezt megfelelően felmértük, a munkafolyamat hatékony lehet. Ha viszont később további alkatrészek módosítása válik szükségessé, azokat külön kell kezelni.

### Fokozatos megközelítés

1.  Először a SimpleSaveAsDesign segítségével létrehozom az új főösszeállítást.

2.  Az új összeállítás ebben az állapotban még a korábbi komponensekre hivatkozik.

3.  Ezután ellenőrzöm, hogy az új munkadarabhoz mely mechanikai elemeket kell ténylegesen módosítani.

4.  A befogóból a SimpleCopyDesign segítségével új változatot készítek.

5.  Módosítom a geometriát, ellenőrzöm a szerelhetőséget, majd szükség esetén az új befogóra cserélem a többi érintett alkatrész is.

A változatlan elemek továbbra is közösek maradnak. A végeredmény két külön összeállítás, amelyek részben közös, részben eltérő komponenseket tartalmaznak. Ennek előnye, hogy az új alkatrészek létrehozásáról csak akkor döntök, amikor már valóban szükség van rájuk. A cserét azonban minden érintett komponensnél következetesen végre kell hajtani.

## Mire kell különösen figyelni?

A módszer egyik alapvető kockázata a közös fájlhivatkozások kezelése. Egy új design létrehozása önmagában nem jelenti azt, hogy az összes alkatrész függetlenné vált. A gép vagy részegység másolása után ezért pontosan tudni kell, mely komponensek a közösek, melyek az újak, és melyeken tervezünk módosítást.

A komponenscserék után a következőket mindenképpen ellenőrizni kell:

- az új és régi hivatkozások helyességét;

- a szerelési kényszereket;

- a komponensek elhelyezkedését és orientációját;

- az alkatrészrajzok modellhivatkozásait;

- az összeállítás frissítését és mentését;

- szükség esetén a darabjegyzéket és a gyártási dokumentációk felülvizsgálatát.

A módosított geometria miatt nem szabad automatikusan feltételezni, hogy minden szerelési kapcsolat változatlanul helyes marad. Egy hivatkozásának sikeres cseréje még nem jelenti a teljes műszaki megfelelőség igazolását. Különösen fontos ez akkor, ha a módosított komponens más csatlakozási méretekkel, munkafelületekkel vagy pozicionáló geometriával rendelkezik.

A módszer használatához tehát nemcsak megfelelő fájlkezelésre, hanem következetes konstrukciós ellenőrzésre is szükség van.

## Mikor nem ezt a módszert választanám?

A fokozatos másolás és komponenscsere nem minden helyzetben a legjobb választás. Ha egy teljes konstrukciót előre meghatározott szabályok szerint kell új cikkszámokkal létrehozni, vagy ha szigorúan szabályozott fájl- és revíziókezelés működik, a beépített eszközök jobb megoldást jelenthetnek. Ugyanez igaz akkor is, ha egy nagyobb összeállítás teljes fájlstruktúráját, kapcsolódó rajzait és függőségeit egyetlen ellenőrzött művelettel kell kezelni.

Az általam használt három segédprogram nem helyettesít teljes körű adatkezelő vagy PDM-rendszert. Nem oldja meg automatikusan a több szintű összeállítások összes hivatkozásának kezelését, a revíziókövetést vagy a teljes dokumentációs struktúra újra generálását.

A céljuk szűkebb:

*a gyakran ismétlődő másolási és komponenscsere-műveletek egyszerűsítése, a tervezési folyamat közben.*

## Miért készítettem saját iLogic-eszközöket?

A három program fejlesztésének kiindulópontja egy egyszerű tapasztalat volt. A mindennapi gépészeti tervezés során sok olyan művelet ismétlődik, amely önmagában nem túl bonyolult, de több lépést, fájlműveletet és ellenőrzést igényel. Ezek egy részét célszerű automatizálni. Nem egy új CAD-rendszert szerettem volna készíteni, hanem olyan kis segédeszközöket, amelyek a meglévő Autodesk Inventor funkcióit a saját munkafolyamatomhoz igazítják.

A **SimpleSaveAsDesign** a főösszeállítás másolását egyszerűsíti. A **SimpleCopyDesign** a kiválasztott komponens másolását és cseréjét kapcsolja össze. A **SimpleReplaceDesign** pedig a már létrehozott új komponensek célzott cseréjét, újra felhasználását segíti.

Mindhárom program külső iLogic-szabályként működik, a jelenlegi kiadások elsődleges tesztkörnyezete Autodesk Inventor 2016. A fejlesztésnél nemcsak a működő funkciókat, hanem a hibakezelést, a referencia-ellenőrzést és a felhasználói munkafolyamat egyszerűségét is fontosnak tartom. A segédprogramok a saját Inventor-automatizálási fejlesztési portfólióm részét képezik, amelyeket alapváltozatát mindenki szabadon, térítésmentesen használhatja.

## Összefoglalás

Egy meglévő konstrukció újra hasznosítása nem feltétlenül jelenti azt, hogy már a projekt kezdetén pontosan tudnunk kell, mely alkatrészeket tartjuk meg és melyeket módosítjuk. Sok esetben célszerűbb lehet fokozatosan kialakítani az új konstrukciót. Először létrehozunk egy új főösszeállítást. A változatlan komponenseket közösen használjuk. A módosítandó alkatrészeket különválasztjuk, majd szükség szerint lecseréljük, szükség esetén a további előfordulásaikkal együtt.

Ez a megközelítés rugalmasságot adhat a tervezés során, de csak akkor működik biztonságosan, ha a hivatkozásokat és a szerelési kapcsolatokat következetesen kezeljük. A három saját fejlesztésű iLogic-segédprogram pontosan ezt a munkafolyamatot támogatja.

A lényeg számomra nem az, hogy minden műveletet automatizáljunk. Hanem az, hogy a

**CAD-rendszer a mérnöki döntéshozatalt támogassa, és ne a szoftver munkafolyamata határozza meg, mikor kell meghoznunk egyes konstrukciós döntéseket.**

<!--## Kapcsolódó iLogic-eszközök és letöltések-->

<!--A cikkben bemutatott három program ingyenesen használható, külső Inventor iLogic-szabályként érhető el. Az első nyilvános, elsősorban Autodesk Inventor 2016 alatt ellenőrzött kiadás letöltései:-->

<!--- **[SimpleSaveAsDesign – ZIP letöltés](https://github.com/lguba71/MyCadTools/releases/download/inventor-free-2026-12-09/SimpleSaveAsDesign.zip)** – főösszeállítás és a kapcsolódó rajz másolása.-->
<!--- **[SimpleCopyDesign – ZIP letöltés](https://github.com/lguba71/MyCadTools/releases/download/inventor-free-2026-12-09/SimpleCopyDesign.zip)** – kiválasztott komponens és rajz másolása, majd egy komponens-előfordulás cseréje.-->
<!--- **[SimpleReplaceDesign – ZIP letöltés](https://github.com/lguba71/MyCadTools/releases/download/inventor-free-2026-12-09/SimpleReplaceDesign.zip)** – már elhelyezett komponensek célzott cseréje.-->

<!--**[MyCadTools – nyilvános szoftverportfólió](https://github.com/lguba71/MyCadTools)** · **[GitHub Releases – verziózott kiadások](https://github.com/lguba71/MyCadTools/releases/tag/inventor-free-2026-12-09)**-->

<!--*Telepítés előtt olvasd el a programhoz tartozó README-fájlt. A szabályokat éles CAD-adatok helyett először mindig másolaton próbáld ki, és ellenőrizd a modellhivatkozásokat, a rajzokat és a szerelési kényszereket.*-->

<!--<small>
<strong>Felelősségi nyilatkozat:</strong> A cikkben bemutatott módszerek és iLogic-segédprogramok használata kizárólag a felhasználó saját felelősségére történik. A felhasználó felel az alkalmazás körülményeiért, az adatok biztonsági mentéséért, valamint a létrehozott CAD-modellek, rajzok és fájlhivatkozások ellenőrzéséért. A szerző a programok használatából eredő adatvesztésért, működési hibákért, közvetlen vagy közvetett károkért nem vállal felelősséget.
</small>-->

<!-- Bemutatóvideó: csak a ténylegesen publikált videó URL-jének ellenőrzése után jelenjen meg itt. -->
