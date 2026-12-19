# Beginner-focused Norwegian-specific grammar. Each entry has matched English/Bokmål prose.
# Examples remain bilingual in both versions.
def specific(add):
    add("specific-v2","V2 word order","V2-regelen",
        'In main statements, the finite verb is the second constituent, not necessarily the second word.',
        'I helsetninger (utsagn) står det finitte verbet som andre setningsledd, ikke nødvendigvis som andre ord.',
        [("I drink coffee in the morning.","Jeg drikker kaffe om morgenen."),("In the morning, I drink coffee.","Om morgenen drikker jeg kaffe."),("At school, he learns Norwegian.","På skolen lærer han norsk."),("Today I will work.","I dag skal jeg jobbe."),("Because he does not work","Fordi han ikke jobber"),("Do you work today?","Jobber du i dag?")],
        [('Fronted phrase + finite verb + subject: Om morgenen drikker jeg kaffe.', 'Innledende ledd + finitt verb + subjekt: Om morgenen drikker jeg kaffe.'), ('Only the finite verb moves: I dag skal jeg jobbe.', 'Bare det finitte verbet flyttes: I dag skal jeg jobbe.'), ('Not normal subordinate/question order. After kanskje, both orders are possible.', 'Gjelder ikke vanlig leddsetningsordstilling eller ja/nei-spørsmål. Etter kanskje er begge ordstillinger mulige.')],
        [("Common mistake","I dag jeg jobber.","I dag jobber jeg.")])
    add("specific-gender","Gender and agreement","Kjønn og samsvarsbøying",
        'Norwegian nouns have three genders. Learn the article and use matching adjective, possessive and demonstrative forms.',
        'Norsk har tre grammatiske kjønn. Lær artikkelen og bruk samsvarsbøyde adjektiv, eiendomsord og pekeord.',
        [("A big car","En stor bil"),("A big book","Ei stor bok"),("A big house","Et stort hus"),("Big houses","Store hus"),("My car / book / house","Bilen min / boka mi / huset mitt"),("This car / book / house","Denne bilen / denne boka / dette huset")],
        [('Neuter adjective: usually -t; plural/definite: usually -e. Exceptions exist.', 'Intetkjønn: vanligvis -t; flertall/bestemt: vanligvis -e. Det finnes unntak.'), ('Bokmål also permits masculine inflection of feminine nouns: ei bok/boka or en bok/boken.', 'Bokmål tillater også hankjønnsbøyning av hunkjønnsord: ei bok/boka eller en bok/boken.')],
        [("Common mistake","Et stor hus.","Et stort hus.")])
    add("specific-definiteness","Double definiteness","Dobbel bestemthet",
        'Without an adjective: bilen. With an adjective: den røde bilen.',
        'Uten adjektiv: bilen. Med adjektiv: den røde bilen.',
        [("A car → the car","En bil → bilen"),("A red car → the red car","En rød bil → den røde bilen"),("A red house → the red house","Et rødt hus → det røde huset"),("Red cars → the red cars","Røde biler → de røde bilene"),("The new book","Den nye boka")],
        [('Den/det/de + definite adjective (usually -e) + definite noun ending.', 'Den/det/de + bestemt adjektiv (vanligvis -e) + bestemt substantiv.'), ('Fixed expressions and names may differ.', 'Faste uttrykk og navn kan avvike.')],
        [("Common mistake","Den rød bil.","Den røde bilen.")])
    add("specific-reflexives","Reflexive possessives","Refleksive eiendomsord",
        'Sin/si/sitt/sine refer to the third-person subject in the same clause; hans/hennes/deres may refer to someone else.',
        'Sin/si/sitt/sine viser tilbake til subjektet i tredje person i samme setning; hans/hennes/deres kan vise til andre.',
        [("He washes his own car.","Han vasker bilen sin."),("He washes another man's car.","Han vasker bilen hans."),("She visits her own mother.","Hun besøker mora si."),("She sells her own house.","Hun selger huset sitt."),("They read their own books.","De leser bøkene sine."),("I wash my own car.","Jeg vasker bilen min."),("His car is red.","Bilen hans er rød.")],
        [('Agree with the possessed noun, not the owner: bilen sin, boka si, huset sitt, bøkene sine.', 'Bøy etter det som eies, ikke eieren: bilen sin, boka si, huset sitt, bøkene sine.'), ('Not normally part of the subject: Bilen hans er rød. For I/you/we use min/din/vår.', 'Normalt ikke del av subjektet: Bilen hans er rød. For jeg/du/vi bruker vi min/din/vår.')],
        [("Common mistake","Hun elsker hunden sitt.","Hun elsker hunden sin.")])
    add("specific-s-verbs","S-verbs","S-verb",
        'An -s ending does not always mark passive; learn the individual meaning.',
        'Endelsen -s betyr ikke alltid passiv; lær betydningen til hvert verb.',
        [("I enjoy living here.","Jeg trives her."),("I think it is good.","Jeg synes det er bra."),("There is a solution.","Det finnes en løsning."),("We meet each other tomorrow.","Vi møtes i morgen."),("See you / talk to you later.","Vi snakkes."),("It feels cold.","Det føles kaldt."),("The car is washed every Monday.","Bilen vaskes hver mandag.")],
        [('Lexical: trives (feel comfortable), synes (think), finnes (exist).', 'Leksikalsk: trives (ha det bra), synes (mene), finnes (eksistere).'), ('Reciprocal: møtes (meet each other), snakkes (talk to each other).', 'Gjensidig: møtes, snakkes.'), ('True passive: vaskes ≈ blir vasket. Past forms vary: trivdes, syntes, møttes.', 'Vanlig passiv: vaskes ≈ blir vasket. Fortidsformene varierer: trivdes, syntes, møttes.')],
        [("Compare passive and reciprocal","Vi vaskes. (We are washed.)","Vi møtes. (We meet each other.)")])
    add("specific-particles","Modal particles","Modalpartikler",
        'Modal particles express attitude or assumptions rather than a fixed English meaning.',
        'Modalpartikler uttrykker holdning eller antakelser, ikke én fast engelsk betydning.',
        [("You know that.","Du vet det."),("You know that, after all.","Du vet jo det."),("You are coming, right?","Du kommer vel?"),("He will probably come.","Han kommer nok."),("Come on, come!","Kom da!"),("Apparently, he is ill.","Han er visst syk."),("Feel free to ask.","Bare spør!"),("That's all right, you know.","Det går jo bra.")],
        [('Jo: shared knowledge; vel: expectation/confirmation; nok: probability/reassurance.', 'Jo: felles kunnskap; vel: antakelse/bekreftelse; nok: sannsynlighet/forsikring.'), ('Da: encouragement/emphasis; visst: reportedly/apparently; bare: permission/encouragement.', 'Da: oppmuntring/ettertrykk; visst: etter det man har hørt/antar; bare: oppfordring/tillatelse.'), ('Usually after the finite verb in main clauses, before it in ordinary subordinate clauses. Meaning depends on context and tone.', 'Vanligvis etter det finitte verbet i helsetninger, foran i vanlige leddsetninger. Betydning avhenger av sammenheng og tonefall.')],
        [])
    add("specific-da-nar","Da vs. når","Da og når",
        'Da = a specific past event or period. Når = repeated, general or future events.',
        'Da = én bestemt hendelse eller periode i fortiden. Når = gjentatte, generelle eller framtidige hendelser.',
        [("When I was a child, I lived in Oslo.","Da jeg var barn, bodde jeg i Oslo."),("When I arrived yesterday, he was there.","Da jeg kom i går, var han der."),("Whenever I visited, she made coffee.","Når jeg kom på besøk, lagde hun kaffe."),("When I am tired, I drink coffee.","Når jeg er trøtt, drikker jeg kaffe."),("When I get home tomorrow, I will call.","Når jeg kommer hjem i morgen, ringer jeg."),("When did you arrive?","Når kom du?")],
        [('Repeated past events also use når.', 'Gjentatte hendelser i fortiden bruker også når.'), ('Question word: always når for when, even in the past: Når kom du?', 'Spørreord: når, også om fortid: Når kom du?')],
        [("Common mistake (specific past period)","Når jeg var barn, bodde jeg i Oslo.","Da jeg var barn, bodde jeg i Oslo.")])
    add("specific-som","Som in indirect questions","Som i indirekte spørsmål",
        'In indirect questions, add som when the question word or phrase is itself the subject.',
        'I indirekte spørsmål bruker vi som når spørreordet eller spørreuttrykket selv er subjekt.',
        [("Who is coming?","Hvem kommer?"),("I know who is coming.","Jeg vet hvem som kommer."),("What happened?","Hva skjedde?"),("I know what happened.","Jeg vet hva som skjedde."),("Who do you love?","Hvem elsker du?"),("I know who you love.","Jeg vet hvem du elsker."),("Which bus goes there?","Hvilken buss går dit?"),("Do you know which bus goes there?","Vet du hvilken buss som går dit?")],
        [('Subject: Hvem kommer? → Jeg vet hvem som kommer.', 'Subjekt: Hvem kommer? → Jeg vet hvem som kommer.'), ('Object: Hvem elsker du? → Jeg vet hvem du elsker. No som.', 'Objekt: Hvem elsker du? → Jeg vet hvem du elsker. Ikke som.'), ('Use subordinate word order: Jeg vet hvor han bor.', 'Bruk leddsetningsordstilling: Jeg vet hvor han bor.')],
        [("Common mistake","Jeg vet hvem kommer.","Jeg vet hvem som kommer.")])
    add("specific-fa","Få constructions","Konstruksjoner med få",
        'Få changes meaning with its complement: get, permission, opportunity or successful result.',
        'Få endrer betydning etter komplementet: motta, tillatelse, mulighet eller oppnådd resultat.',
        [("I get a letter.","Jeg får et brev."),("Am I allowed to leave?","Får jeg gå?"),("I was allowed to leave.","Jeg fikk gå."),("I managed to do it.","Jeg fikk gjort det."),("I got the work finished.","Jeg fikk gjort arbeidet ferdig."),("We'll see.","Vi får se."),("You'll have to try again.","Du får prøve igjen."),("I got to meet her.","Jeg fikk møte henne.")],
        [('Noun: får et brev. Bare infinitive: får gå (may go) / Vi får se.', 'Substantiv: får et brev. Infinitiv uten å: får gå / Vi får se.'), ('Past participle: fikk gjort det (managed to do it); fikk bilen reparert (got it repaired).', 'Perfektum partisipp: fikk gjort det; fikk bilen reparert.'), ('Forms: få – får – fikk – fått.', 'Bøyning: få – får – fikk – fått.')],
        [])
    add("specific-adjective-noun","Adjectives used as nouns","Adjektiv brukt som substantiv",
        'Omit a known noun and keep den/det/de + definite adjective: den store (the big one).',
        'Utelat et kjent substantiv og behold den/det/de + bestemt adjektiv: den store.',
        [("The big car → the big one","Den store bilen → den store"),("The red house → the red one","Det røde huset → det røde"),("The other people → the others","De andre personene → de andre"),("The first book → the first one","Den første boka → den første"),("The most important thing is to try.","Det viktigste er å prøve."),("The young people","De unge")],
        [('Choose gender/number from the omitted noun: den store, det store, de store.', 'Velg kjønn/tall etter det utelatte substantivet: den store, det store, de store.'), ('Det + adjective can express an abstract idea: det viktigste. De + adjective can name a group: de unge.', 'Det + adjektiv kan betegne noe abstrakt: det viktigste. De + adjektiv kan betegne en gruppe: de unge.')],
        [("Common mistake (two alternative books)","Jeg vil ha den rød.","Jeg vil ha den røde.")])
