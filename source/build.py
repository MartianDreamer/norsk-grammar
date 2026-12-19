from html import escape
from pathlib import Path
SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parent
topics=[]
def section(id,en,no,group,summary,rows,notes=(),headers=("English","Norwegian"),extra=""):
    topics.append(dict(id=id,en=en,no=no,group=group,summary=summary,rows=rows,notes=notes,headers=headers,extra=extra))
section("tenses","Verb tenses","Verb og tider","Verbs","Norwegian has fewer distinct tense forms. The verb does not change with the subject.",[
("Present simple","I work","Jeg jobber"),("Present continuous","I am working","Jeg jobber"),("Past simple","I worked","Jeg jobbet"),("Past continuous","I was working","Jeg jobbet"),("Present perfect","I have worked","Jeg har jobbet"),("Present perfect continuous","I have been working","Jeg har jobbet"),("Past perfect","I had worked","Jeg hadde jobbet"),("Future","I will work","Jeg skal jobbe / Jeg vil jobbe"),("Conditional","I would work","Jeg ville jobbet / Jeg ville jobbe"),("Conditional perfect","I would have worked","Jeg ville ha jobbet"),("Infinitive","To work","Å jobbe"),("Imperative","Work!","Jobb!")],["The same form works with jeg, du, han, vi and de.","Norwegian generally uses the simple tense for continuous actions. To emphasize an ongoing action, use holder på å jobbe (am in the process of working).","Skal often expresses plans or intentions; vil can express desire, willingness or a prediction. Use kommer til å for many predictions.","Use the past tense with a finished past time (Jeg jobbet i går); the perfect connects the past to the present (Jeg har jobbet her i tre år)."],("Tense","English","Norwegian"))
section("word-order","Sentence structure","Ordstilling","Sentences","Keep the finite verb in the second constituent of a main statement (V2), not necessarily the second word.",[
("Normal","I work today.","Jeg jobber i dag."),("Fronted adverbial","Today I work.","I dag jobber jeg."),("Negative","I don't work.","Jeg jobber ikke."),("Yes/no question","Do you work?","Jobber du?"),("WH question","Where do you work?","Hvor jobber du?"),("Subordinate","Because I don't work","Fordi jeg ikke jobber"),("Modal + negation","I cannot work.","Jeg kan ikke jobbe."),("Subordinate + modal","Because I cannot work","Fordi jeg ikke kan jobbe")],["Main clause: subject/adverbial + finite verb + remaining elements. Questions without question words put the finite verb first.","In ordinary subordinate clauses, the subject comes before sentence adverbs such as ikke and the finite verb. Norwegian does not use English-style do-support."],("Structure","English","Norwegian"),'''<div class="diagram"><div><small>Main clause · V2</small><div class="tokens"><span>I dag<small>Adverbial</small></span><span class="verb">jobber<small>Finite verb</small></span><span>jeg<small>Subject</small></span><span>ikke<small>Negation</small></span></div></div><div><small>Subordinate clause</small><div class="tokens"><span>fordi<small>Conjunction</small></span><span>jeg<small>Subject</small></span><span>ikke<small>Negation</small></span><span class="verb">jobber<small>Finite verb</small></span></div></div></div>''')
section("nouns","Nouns and articles","Substantiv og artikler","Nouns","In Bokmål, indefinite singular articles indicate gender; definite articles are usually suffixes.",[
("A / an","en bil","ei bok","et hus"),("The","bilen","boka","huset"),("Plural","biler","bøker","hus"),("Definite plural","bilene","bøkene","husene")],["Feminine nouns can use masculine forms in Bokmål: en bok / boken is also correct.","Plural patterns vary, including irregular forms such as bøker and unchanged plurals such as hus."],("English","Masculine","Feminine","Neuter"))
section("adjectives","Adjectives","Adjektiv","Nouns","Adjectives agree with the noun's gender, number and definiteness.",[
("A big car","En stor bil"),("A big house","Et stort hus"),("Big cars","Store biler"),("The big car","Den store bilen"),("The big house","Det store huset"),("The big cars","De store bilene"),("Bigger","Større"),("Biggest","Størst")],["With an adjective, definite phrases usually use double definiteness: den store bilen.","Most adjectives take -t in neuter singular and -e in plural and definite forms; exceptions exist."])
section("pronouns","Pronouns","Pronomen","Nouns","Norwegian distinguishes subject and object pronouns. Possessives that agree with the noun are shown in all their main forms.",[
("I / me / my","jeg","meg","min / mi / mitt / mine"),("You / you / your","du","deg","din / di / ditt / dine"),("He / him / his","han","ham / han","hans"),("She / her / her","hun","henne","hennes"),("It / its","den / det","den / det","dens / dets"),("We / us / our","vi","oss","vår / vårt / våre"),("You (plural) / your","dere","dere","deres"),("They / them / their","de","dem","deres")],["Reflexive object pronouns: meg, deg, seg, oss, dere, seg. Example: Han vasker seg (He washes himself)."],("English","Subject","Object","Possessive"))
section("possessives","Possessives","Eiendomsord","Nouns","Possessives normally follow the definite noun; they may also precede the indefinite noun.",[
("My car","Bilen min / min bil"),("My house","Huset mitt"),("My books","Bøkene mine"),("His car","Bilen hans"),("His own car","Bilen sin"),("He washes his own car.","Han vasker bilen sin."),("He washes another man's car.","Han vasker bilen hans.")],["Sin, si, sitt and sine refer back to a third-person subject and agree with the possessed noun, not its owner.","Preposed possessives often emphasize ownership (min bil)."])
section("demonstratives","Demonstratives","Pekeord","Nouns","Demonstratives agree with gender and number; the noun usually takes the definite form.",[
("This car","Denne bilen"),("This house","Dette huset"),("These cars","Disse bilene"),("That car","Den bilen"),("That house","Det huset"),("Those cars","De bilene")],["Her and der can reinforce proximity or distance: denne bilen her, den bilen der."])
section("modals","Modal verbs","Modalverb","Verbs","Like English, Norwegian modal verbs are followed by an infinitive without å.",[
("Can","kan"),("Could","kunne"),("Must","må"),("Had to","måtte"),("Should","bør"),("Should have","burde ha"),("May / be allowed to","kan / får / få lov til å"),("Will / shall","vil / skal"),("Would","ville"),("I can swim.","Jeg kan svømme."),("You should study.","Du bør studere.")],["May as possibility can be expressed with kan; permission can be expressed with får or får lov til å."])
section("infinitives","Infinitives and gerunds","Infinitiv og gerundium","Verbs","English -ing complements frequently correspond to a Norwegian å-infinitive or clause.",[
("I want to read.","Jeg vil lese."),("I like reading.","Jeg liker å lese."),("I started reading.","Jeg begynte å lese."),("Before leaving","Før jeg drar / før jeg går"),("In order to learn","For å lære")],["Some verbs require å (liker å lese), but modal verbs do not (vil lese).","English verbal nouns may also map to nouns: reading → lesing."])
section("passive","Passive voice","Passiv","Verbs","Bli + participle expresses an action; være + participle often expresses a resulting state; s-passive is common after modals and in instructions.",[
("The house is being built.","Huset blir bygd."),("The house was built.","Huset ble bygd."),("The house has been built.","Huset har blitt bygd."),("The house had been built.","Huset hadde blitt bygd."),("The house will be built.","Huset skal bli bygd."),("The house must be built.","Huset må bygges."),("The house is built (state).","Huset er bygd."),("The car is being repaired.","Bilen blir reparert."),("The car was repaired.","Bilen ble reparert."),("The car has been repaired.","Bilen har blitt reparert."),("The car must be repaired.","Bilen må repareres.")],["Bli-passive changes tense through blir, ble, har blitt and so on.","S-passive often describes instructions, rules or general processes: Søknaden sendes elektronisk (The application is submitted electronically).","Not every -s verb is passive: trives (thrive), synes (think/find) and møtes (meet each other) have other functions."])
section("conjunctions","Conjunctions","Bindeord","Sentences","Coordinating conjunctions join equal units; subordinators introduce subordinate clauses.",[
("And","og"),("But","men"),("Or","eller"),("Because","fordi"),("That","at"),("If (condition)","hvis"),("If / whether (indirect question)","om"),("When","når / da"),("Although","selv om"),("While","mens"),("Before","før"),("After","etter at"),("Who / which / that (relative)","som")],["Use da for a specific past occasion; når for repeated occasions, present or future occasions.","Og, men and eller are coordinating conjunctions; the other examples here typically introduce subordinate clauses."])
section("expressions","Common expressions","Vanlige uttrykk","Sentences","Frequently used grammatical expressions do not always translate word for word.",[
("There is","Det er / Det finnes"),("It is raining","Det regner"),("I have to","Jeg må"),("I am going to","Jeg skal"),("I used to","Jeg pleide å"),("I feel like","Jeg har lyst til å"),("I am looking forward to","Jeg gleder meg til"),("I am about to","Jeg er i ferd med å / Jeg skal til å"),("The more … the better","Jo mer … desto bedre")])
section("relative","Relative clauses","Relativsetninger","Clauses","Norwegian normally uses som for people and things. Som can be omitted when it is the object, but not when it is the subject.",[
("The man who works here","Mannen som jobber her"),("The book which is on the table","Boka som ligger på bordet"),("The car that I bought","Bilen som jeg kjøpte"),("The car I bought","Bilen jeg kjøpte"),("The woman whose son lives here","Kvinnen hvis sønn bor her"),("The place where I live","Stedet der jeg bor"),("Everything that I know","Alt jeg vet")],["Hvis meaning whose is rather formal. Everyday Norwegian frequently rephrases the sentence, for example kvinnen som har en sønn som bor her.","Norwegian often leaves a preposition at the end: personen jeg snakker med (the person I am talking to)."])
section("conditionals","Conditionals","Betingelsessetninger","Clauses","English conditional types have close Norwegian equivalents. Ordinary hvis-clauses follow subordinate word order.",[
("Type 0 · General truth","If you heat ice, it melts.","Hvis du varmer opp is, smelter den."),("Type 1 · Real possibility","If I have time, I will help you.","Hvis jeg har tid, skal jeg hjelpe deg."),("Type 2 · Hypothetical","If I had money, I would buy a house.","Hvis jeg hadde penger, ville jeg kjøpt et hus."),("Type 2 · Advice","If I were you, I would wait.","Hvis jeg var deg, ville jeg ventet."),("Type 3 · Unreal past","If I had known, I would have helped you.","Hvis jeg hadde visst det, ville jeg ha hjulpet deg."),("Mixed · Past → present","If I had studied Norwegian, I would speak it now.","Hvis jeg hadde studert norsk, ville jeg snakket det nå.")],["Type 0: hvis + present → present. Type 1: hvis + present → present / skal / vil + infinitive.","Type 2: hvis + past → ville + infinitive or past participle (ville kjøpe / ville kjøpt).","Type 3: hvis + hadde + past participle → ville ha + past participle (ville ha hjulpet). Ha is often omitted in this construction.","When the hvis-clause is first, main-clause V2 puts the finite verb before the subject: Hvis jeg har tid, skal jeg …"],("Type","English","Norwegian"))
section("reported","Reported speech","Indirekte tale","Clauses","Statements use at, yes/no questions use om, and WH-questions retain their question word. Indirect questions use subordinate word order.",[
("He said that he was tired.","Han sa at han var trøtt."),("He said that he was working.","Han sa at han jobbet."),("He said that he had eaten.","Han sa at han hadde spist."),("He said that he would come.","Han sa at han skulle komme."),("He said that he could help.","Han sa at han kunne hjelpe."),("He asked where I lived.","Han spurte hvor jeg bodde."),("He asked if I was tired.","Han spurte om jeg var trøtt."),("He asked why I didn't work.","Han spurte hvorfor jeg ikke jobbet."),("He told me to wait.","Han ba meg om å vente."),("He told me not to leave.","Han ba meg om ikke å dra.")],["Backshift is common after a past reporting verb: er → var, jobber → jobbet, har → hadde, vil → ville, skal → skulle, kan → kunne, må → måtte.","Backshift is not always necessary when the reported information remains true.","Adjust pronouns and time or place references as needed: jeg → han/hun, i dag → den dagen."],extra='''<div class="mini"><strong>Direct → indirect</strong><p lang="nb">«Jeg er trøtt.» → Han sa at han var trøtt.<br>«Jeg jobber.» → Han sa at han jobbet.<br>«Jeg har spist.» → Han sa at han hadde spist.<br>«Jeg skal komme.» → Han sa at han skulle komme.<br>«Jeg kan hjelpe.» → Han sa at han kunne hjelpe.</p></div>''')
section("noun-clauses","Noun clauses","Substantiviske leddsetninger","Clauses","A noun clause acts as a subject or object. Norwegian commonly uses at, om or a question word.",[
("That","I know that he is right.","Jeg vet at han har rett."),("That","I think that she is coming.","Jeg tror at hun kommer."),("That","I hope that it works.","Jeg håper at det fungerer."),("Subject clause","That he lied surprised me.","At han løy, overrasket meg."),("Subject clause","It is important that you understand.","Det er viktig at du forstår."),("Whether","I don't know whether he is coming.","Jeg vet ikke om han kommer."),("Whether","I wonder if she knows.","Jeg lurer på om hun vet det."),("Subject clause","Whether he agrees is irrelevant.","Om han er enig, er irrelevant."),("WH","I know what you want.","Jeg vet hva du vil ha."),("WH","I know where he lives.","Jeg vet hvor han bor."),("WH","Tell me why you left.","Fortell meg hvorfor du dro."),("WH","I wonder when she will arrive.","Jeg lurer på når hun kommer."),("WH","I know who you are.","Jeg vet hvem du er."),("WH subject","I know who did it.","Jeg vet hvem som gjorde det."),("Free relative","What you said is true.","Det du sa, er sant.")],["At can often be omitted after common verbs such as tror, vet and håper.","Use om in indirect yes/no questions, and hvis for conditions.","When hvem or hva itself is the subject of an embedded question, add som: Hvem kommer? → Jeg vet hvem som kommer. Hva skjedde? → Jeg vet hva som skjedde. If the question word is the object, no som: Hvem elsker du? → Jeg vet hvem du elsker.","Negation normally comes before the finite verb: Han kommer ikke → Jeg vet at han ikke kommer."],("Clause type","English","Norwegian"))
section("key-differences","Key differences","Viktige forskjeller","Reference","A quick checklist for converting English structures into idiomatic Bokmål.",[
("Continuous tense","Usually use the simple tense."),("Questions and negatives","No auxiliary do."),("Main clauses","Finite verb in second position (V2)."),("Subordinate clauses","Subject + sentence adverb + finite verb."),("Nouns","Gender and suffixed definiteness."),("Adjectives","Gender, number and definite agreement."),("Definite adjective phrases","Double definiteness: den store bilen."),("Possessives","Reflexive sin, si, sitt, sine.")],headers=("English feature","Norwegian rule"))
from bokmal import TRANSLATIONS, HEADERS, ROW_LABELS, KEY_ROWS, GROUPS
from specific import specific
from expanded import expanded

def add_specific(id,en,no,en_summary,no_summary,rows,steps,mistakes):
    section(id,en,no,"Norwegian-specific",en_summary,rows)
    topics[-1].update(nb_summary=no_summary,steps=steps,mistakes=mistakes)

specific(add_specific)

def add_expanded(id,en,no,group,en_summary,no_summary,rows,steps,mistakes):
    section(id,en,no,group,en_summary,rows)
    topics[-1].update(nb_summary=no_summary,steps=steps,mistakes=mistakes)

expanded(add_expanded)
groups=list(GROUPS)

def E(s):
    return escape(str(s))

def lang_attr(h):
    if h in ("English","Engelsk"):
        return ' lang="en"'
    if h in ("Norwegian","Norsk","Masculine","Feminine","Neuter","Subject","Object","Possessive","Hankjønn","Hunkjønn","Intetkjønn","Subjekt","Objekt","Eiendomsord"):
        return ' lang="nb"'
    return ""

def html_table(headers,rows,source_headers=None):
    h='<div class="table-wrap"><table><thead><tr>'+''.join('<th scope="col">'+E(c)+'</th>' for c in headers)+'</tr></thead><tbody>'
    for row in rows:
        assert len(row)==len(headers)
        h+='<tr>'+''.join('<td'+lang_attr((source_headers or headers)[i])+'>'+E(c)+'</td>' for i,c in enumerate(row))+'</tr>'
    return h+'</tbody></table></div>'

def render(t,nb=False):
    trans=TRANSLATIONS.get(t['id'])
    summary=(t.get('nb_summary') or trans[0]) if nb else t['summary']
    notes=(trans[1] if trans else []) if nb else t['notes']
    rows=t['rows']
    heads=t['headers']
    if nb:
        if t['id'] in ROW_LABELS:
            assert len(ROW_LABELS[t['id']])==len(rows)
            rows=[(label,*r[1:]) for label,r in zip(ROW_LABELS[t['id']],rows)]
        if t['id']=="key-differences":
            rows=KEY_ROWS
        heads=tuple(HEADERS.get(c,c) for c in heads)
    primary=t['no'] if nb else t['en']
    secondary=t['en'] if nb else t['no']
    extra=t['extra']
    if nb:
        for en,no in [("Main clause · V2","Helsetning · V2"),("Subordinate clause","Leddsetning"),("Adverbial","Adverbial"),("Finite verb","Finitt verb"),("Subject","Subjekt"),("Negation","Nektelse"),("Conjunction","Subjunksjon"),("Direct → indirect","Direkte → indirekte")]:
            extra=extra.replace(en,no)
    steps=''
    if t.get('steps'):
        steps='<div class="steps"><h3>'+('Slik fungerer det' if nb else 'How it works')+'</h3><ol>'+''.join('<li>'+E(item[1 if nb else 0])+'</li>' for item in t['steps'])+'</ol></div>'
    mistakes=''
    if t.get('mistakes'):
        mistakes='<div class="contrast"><h3>'+('Sammenlign' if nb else 'Compare')+'</h3>'
        for label,left,right in t['mistakes']:
            label_nb={'Common mistake':'Vanlig feil','Common mistake (specific past period)':'Vanlig feil (bestemt tidsperiode i fortiden)','Common mistake (two alternative books)':'Vanlig feil (to forskjellige bøker)','Compare passive and reciprocal':'Sammenlign passiv og gjensidig handling'}
            mistake=label.startswith('Common mistake')
            mistakes+='<p class="contrast-label">'+E(label_nb[label] if nb else label)+'</p><div class="contrast-grid"><div'+(' class="incorrect"' if mistake else '')+'><small>'+ (('Feil' if nb else 'Incorrect') if mistake else ('Passiv' if nb else 'Passive'))+'</small><p lang="nb">'+E(left)+'</p></div><div class="correct"><small>'+ (('Riktig' if nb else 'Correct') if mistake else ('Gjensidig' if nb else 'Reciprocal'))+'</small><p lang="nb">'+E(right)+'</p></div></div>'
        mistakes+='</div>'
    return ('<section class="topic" id="'+t['id']+'" data-group="'+E(t['group'])+'" aria-labelledby="'+t['id']+'-title"><header class="topic-head"><div><h2 id="'+t['id']+'-title">'+E(primary)+'</h2><p lang="'+('en' if nb else 'nb')+'" class="subtitle">'+E(secondary)+'</p></div><a class="anchor" href="#'+t['id']+'" aria-label="'+('Lenke til ' if nb else 'Link to ')+E(primary)+'">#</a></header><p class="summary">'+E(summary)+'</p>'+extra+steps+html_table(heads,rows,t['headers'])+mistakes+('<div class="notes"><strong>'+('Husk' if nb else 'Remember')+'</strong><ul>'+''.join('<li>'+E(n)+'</li>' for n in notes)+'</ul></div>' if notes else '')+'</section>')

def build(nb=False):
    lang='nb' if nb else 'en'
    source=(SOURCE / 'template.html').read_text()
    nav=''.join('<div class="nav-group"><h3>'+E(GROUPS[g] if nb else g)+'</h3>'+''.join('<a href="#'+t['id']+'" data-target="'+t['id']+'">'+E(t['no'] if nb else t['en'])+'</a>' for t in topics if t['group']==g)+'</div>' for g in groups)
    content=''.join(('<div class="group-intro" data-group-intro="Norwegian-specific"><h2>'+('Særtrekk ved norsk grammatikk' if nb else 'Norwegian-specific grammar')+'</h2><p>'+('Disse trekkene har ingen enkel én-til-én-motsvarighet på engelsk. Start med forklaringen, les eksemplene og sammenlign de vanlige feilene.' if nb else 'These features have no simple one-to-one equivalent in English. Start with the explanation, study the examples and compare common mistakes.')+'</p></div>' if g=='Norwegian-specific' else '')+''.join(render(t,nb) for t in topics if t['group']==g) for g in groups)
    switches='<nav class="language-switch" aria-label="'+('Språk' if nb else 'Language')+'"><a id="switch-language" hreflang="'+('en' if nb else 'nb')+'" lang="'+('en' if nb else 'nb')+'" href="'+('../' if nb else 'nb/')+'">'+('English' if nb else 'Bokmål')+'</a><span aria-current="page">'+('Bokmål' if nb else 'English')+'</span></nav>'
    result=source.replace('<!--NAV-->',nav).replace('<!--CONTENT-->',content).replace('<!--SWITCH-->',switches).replace('<!--GROUPS-->',''.join('<button type="button" class="filter" data-group="'+E(g)+'" aria-pressed="false">'+E(GROUPS[g] if nb else g)+'</button>' for g in groups))
    if nb:
        options={
            '<html lang="en">':'<html lang="nb">',
            'A quick-reference guide mapping English grammar to Norwegian Bokmål with side-by-side examples.':'En grammatikkoversikt med engelske og norske eksempler side om side.',
            'Norsk grammar · English to Norwegian':'Norsk grammatikk · Engelsk til norsk',
            'NORSK GRAMMAR':'NORSK GRAMMATIKK',
            'Print / PDF':'Skriv ut / PDF',
            'English → Norwegian Bokmål':'Engelsk → norsk bokmål',
            'Grammar, mapped.':'Norsk grammatikk',
            'A practical cheatsheet for turning familiar English grammar into natural Norwegian, with side-by-side examples and the rules that matter.':'En praktisk grammatikkoversikt som viser hvordan engelske konstruksjoner tilsvarer naturlig norsk, med eksempler side om side og forklaringer av særegen norsk grammatikk.',
            'aria-label="Contents"':'aria-label="Innhold"',
            '<summary>Contents</summary>':'<summary>Innhold</summary>',
            'aria-label="Mobile contents"':'aria-label="Innhold på mobil"',
            'Search grammar, e.g. passive, V2, som':'Søk i grammatikken, f.eks. passiv, V2, som',
            'Search cheatsheet':'Søk i grammatikkoversikten',
            '>Clear<':'>Tøm<',
            'Filter by topic':'Filtrer etter emne',
            'Topic navigation':'Emnenavigasjon',
            'Previous topic':'Forrige emne',
            'Next topic':'Neste emne',
            '>Previous<':'>Forrige<',
            '>Next<':'>Neste<',
            '>All<':'>Alle<',
            'All grammar topics':'Alle grammatiske emner',
            'No matching topics':'Ingen emner funnet',
            'Try a different grammar term or clear the filters.':'Prøv et annet søkeord eller fjern filtrene.',
            'English–Norwegian grammar reference · Bokmål':'Engelsk–norsk grammatikkoversikt · Bokmål',
            'Further reading:':'Les mer:',
            'Norwegian on the Web (NTNU)':'Norwegian on the Web (NTNU)',
            'Norwegian dictionaries':'Norske ordbøker',
            "n+' of '+sections.length+' topics'":"n+' av '+sections.length+' emner'"
        }
        for en,no in options.items():
            result=result.replace(en,no)
    out=ROOT / ('nb/index.html' if nb else 'index.html')
    out.parent.mkdir(exist_ok=True)
    out.write_text(result)
    print(out, len(topics),'topics',sum(len(t['rows']) for t in topics),'example rows')
build()
build(True)
