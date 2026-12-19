from html import escape
from pathlib import Path
SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parent
topics=[]
def section(id,en,no,group,summary,rows,notes=(),headers=("English","Norwegian"),extra=""):
    topics.append(dict(id=id,en=en,no=no,group=group,summary=summary,rows=rows,notes=notes,headers=headers,extra=extra))
section("tenses","Verb tenses","Verb og tider","Verbs",'Norwegian uses the same verb form for every subject and usually has no separate continuous tense.',[
("Present simple","I work","Jeg jobber"),("Present continuous","I am working","Jeg jobber"),("Past simple","I worked","Jeg jobbet"),("Past continuous","I was working","Jeg jobbet"),("Present perfect","I have worked","Jeg har jobbet"),("Present perfect continuous","I have been working","Jeg har jobbet"),("Past perfect","I had worked","Jeg hadde jobbet"),("Future","I will work","Jeg skal jobbe / Jeg vil jobbe"),("Conditional","I would work","Jeg ville jobbet / Jeg ville jobbe"),("Conditional perfect","I would have worked","Jeg ville ha jobbet"),("Infinitive","To work","Å jobbe"),("Imperative","Work!","Jobb!")],['Use preterite for finished past events; har + participle connects the past to now.', 'Skal often marks plans; vil marks desire/willingness or prediction; kommer til å often predicts.', 'Holder på å emphasizes an ongoing action.'],("Tense","English","Norwegian"))
section("word-order","Sentence structure","Ordstilling","Sentences",'Main statements follow V2: the finite verb comes second, even after a fronted phrase.',[
("Normal","I work today.","Jeg jobber i dag."),("Fronted adverbial","Today I work.","I dag jobber jeg."),("Negative","I don't work.","Jeg jobber ikke."),("Yes/no question","Do you work?","Jobber du?"),("WH question","Where do you work?","Hvor jobber du?"),("Subordinate","Because I don't work","Fordi jeg ikke jobber"),("Modal + negation","I cannot work.","Jeg kan ikke jobbe."),("Subordinate + modal","Because I cannot work","Fordi jeg ikke kan jobbe")],['Main: Jeg jobber ikke. Subordinate: fordi jeg ikke jobber.', 'Yes/no questions start with the verb: Jobber du? No auxiliary do.'],("Structure","English","Norwegian"),'''<div class="diagram"><div><small>Main clause · V2</small><div class="tokens"><span>I dag<small>Adverbial</small></span><span class="verb">jobber<small>Finite verb</small></span><span>jeg<small>Subject</small></span><span>ikke<small>Negation</small></span></div></div><div><small>Subordinate clause</small><div class="tokens"><span>fordi<small>Conjunction</small></span><span>jeg<small>Subject</small></span><span>ikke<small>Negation</small></span><span class="verb">jobber<small>Finite verb</small></span></div></div></div>''')
section("nouns","Nouns and articles","Substantiv og artikler","Nouns",'Learn the noun with its gender: en, ei or et. Definite articles are usually noun endings.',[
("A / an","en bil","ei bok","et hus"),("The","bilen","boka","huset"),("Plural","biler","bøker","hus"),("Definite plural","bilene","bøkene","husene")],['Feminine nouns may also use masculine forms in Bokmål: en bok / boken.', 'Learn irregular plurals: bok → bøker; hus → hus.'],("English","Masculine","Feminine","Neuter"))
section("adjectives","Adjectives","Adjektiv","Nouns",'Adjectives agree with gender, number and definiteness: stor, stort, store.',[
("A big car","En stor bil"),("A big house","Et stort hus"),("Big cars","Store biler"),("The big car","Den store bilen"),("The big house","Det store huset"),("The big cars","De store bilene"),("Bigger","Større"),("Biggest","Størst")],['Usually add -t for neuter singular, -e for plural and definite forms.', 'Definite phrase: den store bilen (double definiteness).'])
section("pronouns","Pronouns","Pronomen","Nouns",'Subject and object forms differ, as in English. Possessives may agree with the noun.',[
("I / me / my","jeg","meg","min / mi / mitt / mine"),("You / you / your","du","deg","din / di / ditt / dine"),("He / him / his","han","ham / han","hans"),("She / her / her","hun","henne","hennes"),("It / its","den / det","den / det","dens / dets"),("We / us / our","vi","oss","vår / vårt / våre"),("You (plural) / your","dere","dere","deres"),("They / them / their","de","dem","deres")],['Reflexive objects: meg, deg, seg, oss, dere, seg.'],("English","Subject","Object","Possessive"))
section("possessives","Possessives","Eiendomsord","Nouns",'Usually place the possessive after a definite noun: bilen min. Before the noun, use min bil.',[
("My car","Bilen min / min bil"),("My house","Huset mitt"),("My books","Bøkene mine"),("His car","Bilen hans"),("His own car","Bilen sin"),("He washes his own car.","Han vasker bilen sin."),("He washes another man's car.","Han vasker bilen hans.")],['Sin, si, sitt, sine refer back to the third-person subject in the same clause.', 'A preceding possessive often emphasizes ownership.'])
section("demonstratives","Demonstratives","Pekeord","Nouns",'Demonstratives agree with gender and number; follow them with a definite noun.',[
("This car","Denne bilen"),("This house","Dette huset"),("These cars","Disse bilene"),("That car","Den bilen"),("That house","Det huset"),("Those cars","De bilene")],['Denne/den for masculine or feminine; dette/det for neuter; disse/de for plural.', 'Her/der can emphasize distance: denne bilen her, den bilen der.'])
section("modals","Modal verbs","Modalverb","Verbs",'Use an infinitive without å after modal verbs: kan svømme, bør lese.',[
("Can","kan"),("Could","kunne"),("Must","må"),("Had to","måtte"),("Should","bør"),("Should have","burde ha"),("May / be allowed to","kan / får / få lov til å"),("Will / shall","vil / skal"),("Would","ville"),("I can swim.","Jeg kan svømme."),("You should study.","Du bør studere.")],['Kan expresses possibility; får or får lov til å expresses permission.'])
section("infinitives","Infinitives and gerunds","Infinitiv og gerundium","Verbs",'English -ing complements often map to å + infinitive: I like reading → Jeg liker å lese.',[
("I want to read.","Jeg vil lese."),("I like reading.","Jeg liker å lese."),("I started reading.","Jeg begynte å lese."),("Before leaving","Før jeg drar / før jeg går"),("In order to learn","For å lære")],['Omit å after modals: vil lese. A verbal noun may be lesing (reading).'])
section("passive","Passive voice","Passiv","Verbs",'Bli + participle describes an action; være + participle often describes a resulting state.',[
("The house is being built.","Huset blir bygd."),("The house was built.","Huset ble bygd."),("The house has been built.","Huset har blitt bygd."),("The house had been built.","Huset hadde blitt bygd."),("The house will be built.","Huset skal bli bygd."),("The house must be built.","Huset må bygges."),("The house is built (state).","Huset er bygd."),("The car is being repaired.","Bilen blir reparert."),("The car was repaired.","Bilen ble reparert."),("The car has been repaired.","Bilen har blitt reparert."),("The car must be repaired.","Bilen må repareres.")],['S-passive is common after modals and in instructions: må repareres, sendes elektronisk.', 'Not every -s verb is passive: trives, synes, møtes.'])
section("conjunctions","Conjunctions","Bindeord","Sentences",'Og, men and eller coordinate clauses. Subordinators such as at, fordi and hvis introduce subordinate clauses.',[
("And","og"),("But","men"),("Or","eller"),("Because","fordi"),("That","at"),("If (condition)","hvis"),("If / whether (indirect question)","om"),("When","når / da"),("Although","selv om"),("While","mens"),("Before","før"),("After","etter at"),("Who / which / that (relative)","som")],['Da: a specific past occasion. Når: repeated, general or future occasions.'])
section("expressions","Common expressions","Vanlige uttrykk","Sentences",'Learn these common constructions as whole expressions, not word for word.',[
("There is","Det er / Det finnes"),("It is raining","Det regner"),("I have to","Jeg må"),("I am going to","Jeg skal"),("I used to","Jeg pleide å"),("I feel like","Jeg har lyst til å"),("I am looking forward to","Jeg gleder meg til"),("I am about to","Jeg er i ferd med å / Jeg skal til å"),("The more … the better","Jo mer … desto bedre")])
section("relative","Relative clauses","Relativsetninger","Clauses",'Use som for both people and things; omit it only when it is the object.',[
("The man who works here","Mannen som jobber her"),("The book which is on the table","Boka som ligger på bordet"),("The car that I bought","Bilen som jeg kjøpte"),("The car I bought","Bilen jeg kjøpte"),("The woman whose son lives here","Kvinnen hvis sønn bor her"),("The place where I live","Stedet der jeg bor"),("Everything that I know","Alt jeg vet")],['Whose = hvis (formal); everyday Norwegian often rephrases.', 'A preposition can remain at the end: personen jeg snakker med.'])
section("conditionals","Conditionals","Betingelsessetninger","Clauses",'Hvis introduces a condition. If it comes first, the main clause has V2: Hvis jeg har tid, skal jeg …',[
("Type 0 · General truth","If you heat ice, it melts.","Hvis du varmer opp is, smelter den."),("Type 1 · Real possibility","If I have time, I will help you.","Hvis jeg har tid, skal jeg hjelpe deg."),("Type 2 · Hypothetical","If I had money, I would buy a house.","Hvis jeg hadde penger, ville jeg kjøpt et hus."),("Type 2 · Advice","If I were you, I would wait.","Hvis jeg var deg, ville jeg ventet."),("Type 3 · Unreal past","If I had known, I would have helped you.","Hvis jeg hadde visst det, ville jeg ha hjulpet deg."),("Mixed · Past → present","If I had studied Norwegian, I would speak it now.","Hvis jeg hadde studert norsk, ville jeg snakket det nå.")],['0: present → present. 1: present → present / skal / vil + infinitive.', '2: past → ville + infinitive or participle.', '3: hadde + participle → ville ha + participle. Ha is often omitted.'],("Type","English","Norwegian"))
section("reported","Reported speech","Indirekte tale","Clauses",'Use at for statements, om for yes/no questions and the question word for other indirect questions.',[
("He said that he was tired.","Han sa at han var trøtt."),("He said that he was working.","Han sa at han jobbet."),("He said that he had eaten.","Han sa at han hadde spist."),("He said that he would come.","Han sa at han skulle komme."),("He said that he could help.","Han sa at han kunne hjelpe."),("He asked where I lived.","Han spurte hvor jeg bodde."),("He asked if I was tired.","Han spurte om jeg var trøtt."),("He asked why I didn't work.","Han spurte hvorfor jeg ikke jobbet."),("He told me to wait.","Han ba meg om å vente."),("He told me not to leave.","Han ba meg om ikke å dra.")],['Backshift often follows a past reporting verb: er → var; har → hadde; vil → ville; skal → skulle; kan → kunne; må → måtte.', 'Retain the original tense if still true; adjust pronouns/time as needed.', 'Indirect questions use subordinate word order.'],extra='''<div class="mini"><strong>Direct → indirect</strong><p lang="nb">«Jeg er trøtt.» → Han sa at han var trøtt.<br>«Jeg jobber.» → Han sa at han jobbet.<br>«Jeg har spist.» → Han sa at han hadde spist.<br>«Jeg skal komme.» → Han sa at han skulle komme.<br>«Jeg kan hjelpe.» → Han sa at han kunne hjelpe.</p></div>''')
section("noun-clauses","Noun clauses","Substantiviske leddsetninger","Clauses",'A noun clause acts as a subject or object: at, om or a question word introduces it.',[
("That","I know that he is right.","Jeg vet at han har rett."),("That","I think that she is coming.","Jeg tror at hun kommer."),("That","I hope that it works.","Jeg håper at det fungerer."),("Subject clause","That he lied surprised me.","At han løy, overrasket meg."),("Subject clause","It is important that you understand.","Det er viktig at du forstår."),("Whether","I don't know whether he is coming.","Jeg vet ikke om han kommer."),("Whether","I wonder if she knows.","Jeg lurer på om hun vet det."),("Subject clause","Whether he agrees is irrelevant.","Om han er enig, er irrelevant."),("WH","I know what you want.","Jeg vet hva du vil ha."),("WH","I know where he lives.","Jeg vet hvor han bor."),("WH","Tell me why you left.","Fortell meg hvorfor du dro."),("WH","I wonder when she will arrive.","Jeg lurer på når hun kommer."),("WH","I know who you are.","Jeg vet hvem du er."),("WH subject","I know who did it.","Jeg vet hvem som gjorde det."),("Free relative","What you said is true.","Det du sa, er sant.")],['At is often optional after common verbs like tror, vet, håper.', 'Indirect yes/no question: om. Condition: hvis (or om/dersom).', 'Add som after a question word that is the subject; use subordinate order: hvem som ikke kommer.'],("Clause type","English","Norwegian"))
section("key-differences","Key differences","Viktige forskjeller","Reference",'The main English-to-Norwegian grammar differences at a glance.',[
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
    rule_items=[item[1 if nb else 0] for item in t.get('steps',[])]+list(notes)
    rules='<ul class="rules">'+''.join('<li>'+E(item)+'</li>' for item in rule_items)+'</ul>' if rule_items else ''
    mistakes=''
    if t.get('mistakes'):
        mistakes='<div class="contrast"><h3>'+('Sammenlign' if nb else 'Compare')+'</h3>'
        for label,left,right in t['mistakes']:
            label_nb={'Common mistake':'Vanlig feil','Common mistake (specific past period)':'Vanlig feil (bestemt tidsperiode i fortiden)','Common mistake (two alternative books)':'Vanlig feil (to forskjellige bøker)','Compare passive and reciprocal':'Sammenlign passiv og gjensidig handling'}
            mistake=label.startswith('Common mistake')
            mistakes+='<p class="contrast-label">'+E(label_nb[label] if nb else label)+'</p><div class="contrast-grid"><div'+(' class="incorrect"' if mistake else '')+'><small>'+ (('Feil' if nb else 'Incorrect') if mistake else ('Passiv' if nb else 'Passive'))+'</small><p lang="nb">'+E(left)+'</p></div><div class="correct"><small>'+ (('Riktig' if nb else 'Correct') if mistake else ('Gjensidig' if nb else 'Reciprocal'))+'</small><p lang="nb">'+E(right)+'</p></div></div>'
        mistakes+='</div>'
    return ('<section class="topic" id="'+t['id']+'" data-group="'+E(t['group'])+'" aria-labelledby="'+t['id']+'-title"><header class="topic-head"><div><h2 id="'+t['id']+'-title">'+E(primary)+'</h2><p lang="'+('en' if nb else 'nb')+'" class="subtitle">'+E(secondary)+'</p></div><a class="anchor" href="#'+t['id']+'" aria-label="'+('Lenke til ' if nb else 'Link to ')+E(primary)+'">#</a></header><p class="summary">'+E(summary)+'</p>'+rules+extra+html_table(heads,rows,t['headers'])+mistakes+'</section>')

def build(nb=False):
    lang='nb' if nb else 'en'
    source=(SOURCE / 'template.html').read_text()
    nav=''.join('<div class="nav-group"><h3>'+E(GROUPS[g] if nb else g)+'</h3>'+''.join('<a href="#'+t['id']+'" data-target="'+t['id']+'">'+E(t['no'] if nb else t['en'])+'</a>' for t in topics if t['group']==g)+'</div>' for g in groups)
    content=''.join(('<div class="group-intro" data-group-intro="Norwegian-specific"><h2>'+('Særtrekk ved norsk grammatikk' if nb else 'Norwegian-specific grammar')+'</h2><p>'+('Grammatiske trekk uten en enkel motsvarighet på engelsk.' if nb else 'Grammar features without a direct English equivalent.')+'</p></div>' if g=='Norwegian-specific' else '')+''.join(render(t,nb) for t in topics if t['group']==g) for g in groups)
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
            'English-to-Norwegian grammar rules and examples.':'Engelsk–norsk grammatikk med regler og eksempler.',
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
