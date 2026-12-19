# Bokmål explanations and translated reference labels.
# Example sentences remain side-by-side, so English learners never lose the mapping.
TRANSLATIONS = {
"tenses": ('Norsk bruker samme verbform for alle subjekt og har vanligvis ingen egen progressiv tidsform.', ['Bruk preteritum om avsluttede hendelser; har + partisipp knytter fortid til nåtid.', 'Skal uttrykker ofte planer; vil uttrykker ønske, vilje eller forventning; kommer til å brukes ofte om framtid.', 'Holder på å framhever en pågående handling.']),
"word-order": ('Helsetninger følger V2: Det finitte verbet står på andre plass, også etter et innledende ledd.', ['Helsetning: Jeg jobber ikke. Leddsetning: fordi jeg ikke jobber.', 'Ja/nei-spørsmål begynner med verbet: Jobber du? Ikke noe hjelpeverb tilsvarende do.']),
"nouns": ('Lær substantivet med kjønn: en, ei eller et. Bestemthet uttrykkes vanligvis med endelser.', ['Hunkjønnsord kan også bøyes som hankjønn: en bok / boken.', 'Lær uregelmessig flertall: bok → bøker; hus → hus.']),
"adjectives": ('Adjektiv bøyes etter kjønn, tall og bestemthet: stor, stort, store.', ['Vanligvis -t i intetkjønn entall og -e i flertall og bestemt form.', 'Bestemt frase: den store bilen (dobbel bestemthet).']),
"pronouns": ('Subjekts- og objektsformer er ulike, som på engelsk. Eiendomsord kan samsvarsbøyes.', ['Refleksive objektsformer: meg, deg, seg, oss, dere, seg.']),
"possessives": ('Sett vanligvis eiendomsordet etter et bestemt substantiv: bilen min. Foran substantivet: min bil.', ['Sin, si, sitt, sine viser tilbake til subjektet i tredje person i samme leddsetning eller helsetning.', 'Et foranstilt eiendomsord framhever ofte eierskapet.']),
"demonstratives": ('Pekeord bøyes etter kjønn og tall; substantivet som følger, står i bestemt form.', ['Denne/den i hankjønn og hunkjønn; dette/det i intetkjønn; disse/de i flertall.', 'Her/der kan framheve avstand: denne bilen her, den bilen der.']),
"modals": ('Bruk infinitiv uten å etter modalverb: kan svømme, bør lese.', ['Kan uttrykker mulighet; får eller får lov til å uttrykker tillatelse.']),
"infinitives": ('Engelske -ing-komplement tilsvarer ofte å + infinitiv: I like reading → Jeg liker å lese.', ['Utelat å etter modalverb: vil lese. Et verbalsubstantiv kan være lesing.']),
"passive": ('Bli + partisipp beskriver en handling; være + partisipp beskriver ofte en tilstand.', ['S-passiv er vanlig etter modalverb og i instrukser: må repareres, sendes elektronisk.', 'Ikke alle s-verb er passive: trives, synes, møtes.']),
"conjunctions": ('Og, men og eller binder sammen likeverdige ledd. Subjunksjoner som at, fordi og hvis innleder leddsetninger.', ['Da: en bestemt hendelse i fortid. Når: gjentatte, generelle eller framtidige hendelser.']),
"expressions": ('Lær disse vanlige konstruksjonene som hele uttrykk, ikke ord for ord.', []),
"relative": ('Bruk som om både personer og ting; utelat det bare når det er objekt.', ['Whose = hvis (formelt); i dagligtale formuleres det ofte annerledes.', 'En preposisjon kan stå til slutt: personen jeg snakker med.']),
"conditionals": ('Hvis innleder en betingelse. Står hvis-setningen først, følger hovedsetningen V2: Hvis jeg har tid, skal jeg …', ['0: presens → presens. 1: presens → presens / skal / vil + infinitiv.', '2: preteritum → ville + infinitiv eller partisipp.', '3: hadde + partisipp → ville ha + partisipp. Ha utelates ofte.']),
"reported": ('Bruk at for utsagn, om for ja/nei-spørsmål og spørreordet for andre indirekte spørsmål.', ['Tidsforskyvning er vanlig etter et utsagnsverb i fortid: er → var; har → hadde; vil → ville; skal → skulle; kan → kunne; må → måtte.', 'Behold opprinnelig tid hvis utsagnet fortsatt er sant; tilpass pronomen og tidsuttrykk.', 'Indirekte spørsmål har leddsetningsordstilling.']),
"noun-clauses": ('En substantivisk leddsetning fungerer som subjekt eller objekt og innledes med at, om eller et spørreord.', ['At kan ofte utelates etter tror, vet, håper.', 'Indirekte ja/nei-spørsmål: om. Betingelse: hvis (eller om/dersom).', 'Legg til som etter et spørreord som er subjekt; bruk leddsetningsordstilling: hvem som ikke kommer.']),
"key-differences": ('De viktigste forskjellene mellom engelsk og norsk.', [])
}
HEADERS = {"English":"Engelsk","Norwegian":"Norsk","Tense":"Tidsform","Structure":"Setningstype","Masculine":"Hankjønn","Feminine":"Hunkjønn","Neuter":"Intetkjønn","Subject":"Subjekt","Object":"Objekt","Possessive":"Eiendomsord","Type":"Type","Clause type":"Leddsetningstype","English feature":"Engelsk trekk","Norwegian rule":"Norsk regel"}
ROW_LABELS = {
"tenses":["Presens","Pågående handling i nåtid","Preteritum","Pågående handling i fortid","Presens perfektum","Pågående handling fram til nå","Preteritum perfektum","Framtid","Hypotetisk framtid/nåtid","Hypotetisk fortid","Infinitiv","Imperativ"],
"word-order":["Vanlig utsagn","Innledende adverbial","Nektelse","Ja/nei-spørsmål","Spørreordsspørsmål","Leddsetning","Modalverb og nektelse","Leddsetning med modalverb"],
"nouns":["Ubestemt entall (a/an)","Bestemt entall (the)","Ubestemt flertall","Bestemt flertall"],
"conditionals":["Type 0 · Generell sannhet","Type 1 · Reell mulighet","Type 2 · Hypotetisk situasjon","Type 2 · Råd","Type 3 · Uvirkelig fortid","Blandet · Fortid → nåtid"],
"noun-clauses":["At-setning","At-setning","At-setning","Subjektssetning","Subjektssetning","Om-setning","Om-setning","Subjektssetning","Spørreord","Spørreord","Spørreord","Spørreord","Spørreord","Spørreord som subjekt","Fri relativsetning"]
}
KEY_ROWS=[
("Pågående tidsform","Bruk vanligvis den enkle tidsformen."),
("Spørsmål og nektelser","Ikke noe hjelpeverb tilsvarende do."),
("Helsetninger","Det finitte verbet står på andre plass (V2)."),
("Leddsetninger","Subjekt + setningsadverb + finitt verb."),
("Substantiv","Grammatisk kjønn og bestemthetsendelser."),
("Adjektiv","Samsvarsbøying etter kjønn, tall og bestemthet."),
("Adjektiv i bestemt substantivfrase","Dobbel bestemthet: den store bilen."),
("Eiendomsord","Refleksive former: sin, si, sitt, sine.")
]
GROUPS={"Verbs":"Verb","Sentences":"Setninger","Nouns":"Substantiv","Clauses":"Leddsetninger","Norwegian-specific":"Særtrekk ved norsk","Reference":"Referanse"}
