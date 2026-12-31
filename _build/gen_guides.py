import json, re
exec(open('gen_pages.py',encoding='utf-8').read().split("page('merci.html'")[0])
BASE='https://punaises-de-lit-toulouse.fr/'
DATE='2026-09-28'
GUIDES=[
 ('prix-traitement-punaises-de-lit-toulouse.html',"Prix d'un traitement à Toulouse"),
 ('detection-canine-punaises-de-lit-toulouse.html','Détection canine'),
 ('reconnaitre-punaises-de-lit.html','Reconnaître les punaises de lit'),
 ('que-faire-punaises-de-lit.html','Que faire en attendant le pro'),
 ('punaises-de-lit-locataire-proprietaire.html','Locataire ou propriétaire : qui paie ?'),
 ('punaises-de-lit-etudiants-toulouse.html','Étudiants : résidence, Crous, colocation'),
 ('combien-de-temps-se-debarrasser-punaises-de-lit.html','Combien de temps pour s\'en débarrasser ?'),
 ('faut-il-jeter-matelas-punaises-de-lit.html','Faut-il jeter son matelas ?'),
 ('vapeur-seche-punaises-de-lit.html','Traitement à la vapeur sèche'),
 ('punaises-de-lit-voyage-hotel.html','Voyage et hôtel : ne pas les ramener'),
 ('piqures-punaises-de-lit.html','Piqûres : reconnaître et soulager'),
 ('terre-de-diatomee-insecticides-remedes-punaises-de-lit.html','Diatomée, insecticides, remèdes maison'),
 ('punaises-de-lit-copropriete-syndic.html','Copropriété : le rôle du syndic'),
 ('punaises-de-lit-tournefeuille.html','Punaises de lit à Tournefeuille'),
 ('punaises-de-lit-castanet-tolosan.html','Punaises de lit à Castanet-Tolosan'),
 ('punaises-de-lit-ramonville-saint-agne.html','Punaises de lit à Ramonville-Saint-Agne'),
 ('punaises-de-lit-balma.html','Punaises de lit à Balma'),
 ('punaises-de-lit-colomiers.html','Punaises de lit à Colomiers'),
 ('punaises-de-lit-cugnaux.html','Punaises de lit à Cugnaux'),
 ('punaises-de-lit-l-union.html',"Punaises de lit à L'Union"),
 ('punaises-de-lit-blagnac.html','Punaises de lit à Blagnac'),
 ('punaises-de-lit-muret.html','Punaises de lit à Muret'),
 ('punaises-de-lit-saint-orens-de-gameville.html','Punaises de lit à Saint-Orens-de-Gameville'),
 ('punaises-de-lit-plaisance-du-touch.html','Punaises de lit à Plaisance-du-Touch'),
 ('punaises-de-lit-portet-sur-garonne.html','Punaises de lit à Portet-sur-Garonne'),
 ('punaises-de-lit-aucamville.html','Punaises de lit à Aucamville'),
]
MOIS=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']
def fr_date(d):
    y,m,j=d.split('-'); return f"{int(j)} {MOIS[int(m)-1]} {y}"

def guide(fn,title,desc,h1,crumb,body,faq=None,date=None):
    date=date or DATE
    ld=[{"@context":"https://schema.org","@type":"Article","headline":h1,"description":desc,"datePublished":date,"dateModified":date,"inLanguage":"fr-FR","mainEntityOfPage":BASE+fn,"image":BASE+"og-image.png","author":{"@type":"Organization","name":"Tada House","url":BASE},"publisher":{"@type":"Organization","name":"Tada House","logo":{"@type":"ImageObject","url":BASE+"favicon.svg"}}},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Punaises de lit Toulouse","item":BASE},{"@type":"ListItem","position":2,"name":crumb,"item":BASE+fn}]}]
    if faq:
        ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]})
        body+='<h2>Questions fréquentes</h2>'+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in faq)
    rel=''.join(f'<li><a href="/{f}">{t}</a></li>' for f,t in GUIDES if f!=fn)
    full=f'''<div class="wrap page"><article class="prose">
<nav class="crumbs" aria-label="Fil d'Ariane"><a href="/">Accueil</a> › {crumb}</nav>
<h1>{h1}</h1>
<p class="updated">Mis à jour le {fr_date(date)}</p>
{body}
<div class="cta-box"><h2>Un professionnel certifié vous rappelle</h2><p>Décrivez votre situation en une minute. Une entreprise locale vous rappelle pour un diagnostic et un devis gratuits, sans engagement.</p><a class="btn" href="/#devis">Demander mon devis gratuit <svg aria-hidden="true"><use href="#i-arrow"/></svg></a></div>
<div class="related"><h2>À lire aussi</h2><ul>{rel}</ul></div>
</article></div>
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>'''
    page(fn,title,desc,full,robots="index, follow",canon=fn)
    # add OG tags
    h=open(fn,encoding='utf-8').read()
    og=f'''<meta property="og:type" content="article">
<meta property="og:title" content="{h1}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE+fn}">
<meta property="og:image" content="{BASE}og-image.png">
<meta property="og:locale" content="fr_FR">'''
    h=h.replace('<meta name="theme-color"',og+'\n<meta name="theme-color"',1)
    open(fn,'w',encoding='utf-8').write(h)

# 1. PRIX
guide('prix-traitement-punaises-de-lit-toulouse.html',
"Prix traitement punaises de lit Toulouse : tarifs 2026 par méthode",
"Combien coûte un traitement contre les punaises de lit à Toulouse ? Fourchettes de prix 2026 par méthode, facteurs qui font varier le devis et pièges à éviter.",
"Prix d'un traitement contre les punaises de lit à Toulouse",
"Prix d'un traitement",
'''<p class="intro">À Toulouse comme ailleurs, le prix d'un traitement contre les punaises de lit va d'environ 150 € pour une détection à plusieurs milliers d'euros pour un traitement thermique complet. L'écart s'explique par la méthode, la surface à traiter et le niveau d'infestation. Voici les repères utiles pour lire un devis.</p>
<h2>Les fourchettes de prix par méthode</h2>
<div class="table-scroll"><table>
<thead><tr><th>Méthode</th><th>Prix indicatif TTC</th><th>Pour quel cas</th></tr></thead>
<tbody>
<tr><td>Détection canine</td><td>150 à 300 €</td><td>Confirmer une infestation, localiser les foyers, contrôler après traitement</td></tr>
<tr><td>Traitement chimique (biocide)</td><td>170 à 450 €</td><td>Infestation légère à moyenne, en général 2 passages espacés de 2 à 3 semaines</td></tr>
<tr><td>Vapeur sèche</td><td>350 à 1 300 €</td><td>Literie, textiles, logements avec enfants ou animaux, souvent combinée au chimique</td></tr>
<tr><td>Thermique ou cryogénie</td><td>1 000 à 4 000 €</td><td>Infestation importante, grands volumes, lieux sensibles</td></tr>
</tbody></table></div>
<p class="note">Fourchettes indicatives relevées sur des sources publiques en 2026. Seul le devis établi après diagnostic fait foi.</p>
<h2>Ce qui fait varier le prix</h2>
<ul>
<li><strong>La surface et le nombre de pièces touchées.</strong> Un studio avec une seule chambre infestée coûte beaucoup moins cher qu'une maison entière.</li>
<li><strong>Le niveau d'infestation.</strong> Quelques insectes dans un matelas se traitent vite ; des punaises dans les plinthes, les prises et les meubles demandent plus de temps et parfois plusieurs méthodes.</li>
<li><strong>Le nombre de passages.</strong> Les produits biocides n'agissent pas sur les œufs : un second passage, 2 à 3 semaines plus tard, est presque toujours nécessaire. Vérifiez qu'il est inclus dans le prix.</li>
<li><strong>L'encombrement du logement.</strong> Plus il y a d'objets et de recoins, plus la préparation et le traitement sont longs.</li>
<li><strong>Le contrôle final.</strong> Certaines entreprises incluent une détection canine de fin de traitement, d'autres la facturent en plus.</li>
</ul>
<h2>Comment lire un devis</h2>
<p>Un devis sérieux précise la méthode employée, le nombre de passages, les pièces traitées, les produits utilisés, la préparation demandée avant l'intervention et la garantie éventuelle en cas de réapparition. L'entreprise qui applique des produits biocides doit détenir le certificat <strong>Certibiocide</strong> : demandez-le, c'est la première garantie de sérieux.</p>
<h2>Les pièges à éviter</h2>
<ul>
<li>Un prix très bas annoncé au téléphone sans diagnostic : il cache souvent un seul passage ou des suppléments.</li>
<li>Une pression pour intervenir le soir même avec un paiement immédiat en espèces.</li>
<li>Un devis sans mention du nombre de passages ni de garantie.</li>
</ul>
<p>Si vous êtes locataire, le coût du traitement est en principe à la charge du propriétaire. Consultez notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire : qui paie ?</a></p>''',
faq=[("Combien coûte un traitement contre les punaises de lit pour un appartement à Toulouse ?","Pour un appartement avec une infestation légère à moyenne, comptez le plus souvent entre 170 et 450 € pour un traitement chimique en deux passages, et entre 350 et 1 300 € pour un traitement à la vapeur sèche. Le devis dépend de la surface et du niveau d'infestation."),
("Pourquoi faut-il souvent deux passages ?","Les produits biocides tuent les punaises adultes et les larves mais pas les œufs. Un second passage 2 à 3 semaines plus tard élimine les punaises nées entre-temps, avant qu'elles puissent pondre."),
("Le diagnostic est-il payant ?","Beaucoup d'entreprises toulousaines proposent un diagnostic gratuit avant devis. La détection canine, plus précise, est généralement facturée entre 150 et 300 €.")])

# 2. DETECTION CANINE
guide('detection-canine-punaises-de-lit-toulouse.html',
"Détection canine punaises de lit Toulouse : prix et fonctionnement",
"Chien détecteur de punaises de lit à Toulouse : comment se déroule une inspection, quand la demander, combien elle coûte et comment choisir une équipe sérieuse.",
"Détection canine des punaises de lit à Toulouse",
"Détection canine",
'''<p class="intro">Un chien spécialement dressé repère l'odeur des punaises de lit vivantes et de leurs œufs, même cachés dans une plinthe ou un sommier. En quelques minutes par pièce, il indique les zones infestées. C'est la méthode la plus fiable pour confirmer un doute ou vérifier qu'un traitement a fonctionné.</p>
<h2>Comment se déroule une inspection</h2>
<ol>
<li>Le maître-chien vous interroge sur les signes observés et les pièces concernées.</li>
<li>Le chien inspecte chaque pièce : lits, canapés, meubles, plinthes, rideaux. Il marque l'arrêt (en général en s'asseyant) devant une zone suspecte.</li>
<li>Le technicien vérifie visuellement les zones marquées et vous remet un compte rendu, souvent avec un plan des foyers.</li>
</ol>
<p>Comptez de 30 minutes à une heure pour un appartement. Aérez sans parfumer le logement avant la visite et évitez d'utiliser un insecticide dans les jours qui précèdent, qui pourrait gêner le chien.</p>
<h2>Quand faire appel à un chien détecteur</h2>
<ul>
<li><strong>En cas de doute</strong> : piqûres sans insecte visible, qui peuvent venir d'autres causes.</li>
<li><strong>Avant un traitement</strong> : pour traiter seulement les pièces touchées et réduire la facture.</li>
<li><strong>Après un traitement</strong> : pour contrôler qu'il ne reste aucun foyer actif.</li>
<li><strong>Avant d'emménager ou d'acheter</strong> un meuble ou un logement, et pour les hôtels et locations saisonnières.</li>
</ul>
<h2>Combien coûte une détection canine à Toulouse</h2>
<p>Les prix observés à Toulouse se situent en général entre <strong>150 et 300 € TTC</strong> pour un logement, selon la surface. À titre d'exemple, une entreprise toulousaine affiche en 2026 175 € pour un studio ou un T2, 200 € pour un T3, 225 € pour un T4 et 275 € pour un T5. Certaines entreprises déduisent le prix de la détection du traitement si vous le leur confiez.</p>
<h2>Bien choisir son équipe cynophile</h2>
<p>Demandez si le chien est certifié pour la détection des punaises de lit et à quelle fréquence il est réévalué, si le compte rendu est écrit, et si l'entreprise peut aussi réaliser le traitement. Un chien fatigue vite : pour un grand logement, une équipe sérieuse prévoit des pauses.</p>''')

# 3. RECONNAITRE
guide('reconnaitre-punaises-de-lit.html',
"Reconnaître les punaises de lit : insecte, piqûres, signes (guide)",
"Comment savoir si vous avez des punaises de lit ? Taille et aspect de l'insecte, piqûres typiques, taches, mues et confusions fréquentes avec d'autres nuisibles.",
"Comment reconnaître les punaises de lit",
"Reconnaître les punaises de lit",
'''<p class="intro">Les punaises de lit se cachent le jour et sortent la nuit pour piquer. On les découvre souvent par leurs piqûres ou leurs traces avant de voir l'insecte. Voici les signes fiables pour savoir si vous êtes concerné.</p>
<h2>À quoi ressemble une punaise de lit</h2>
<ul>
<li><strong>Taille</strong> : celle d'un pépin de pomme, 5 à 7 mm pour un adulte. Les larves sont plus petites et plus claires.</li>
<li><strong>Forme</strong> : ovale et très plate, ce qui lui permet de se glisser dans les coutures et les fentes.</li>
<li><strong>Couleur</strong> : brun à brun-rouge, plus rouge et plus gonflée après un repas de sang.</li>
<li><strong>Comportement</strong> : elle ne saute pas et ne vole pas. Elle marche et se déplace d'un logement à l'autre par les bagages, les meubles et les vêtements.</li>
</ul>
<h2>Les signes d'une infestation</h2>
<ul>
<li><strong>Des piqûres au réveil</strong>, souvent groupées par 3 ou 4 ou alignées, sur les parties du corps découvertes la nuit. Elles ressemblent à des piqûres de moustique et démangent. Certaines personnes ne réagissent pas du tout.</li>
<li><strong>Des petits points noirs</strong> sur le matelas, les coutures, le sommier ou le mur derrière la tête de lit : ce sont les déjections.</li>
<li><strong>Des traces de sang</strong> sur les draps.</li>
<li><strong>Des œufs blancs</strong> d'environ 1 mm et des <strong>mues</strong> translucides dans les recoins.</li>
<li><strong>Une odeur</strong> douceâtre dans les cas d'infestation importante.</li>
</ul>
<h2>Où regarder</h2>
<p>Commencez par le lit : coutures et étiquettes du matelas, sommier, lattes, tête de lit. Élargissez ensuite aux plinthes, aux prises électriques, aux cadres, aux rideaux, au canapé et aux meubles proches. Une lampe torche et une carte de crédit glissée dans les fentes aident à les faire sortir.</p>
<h2>Les confusions fréquentes</h2>
<ul>
<li><strong>Les puces</strong> sautent et piquent surtout les chevilles, souvent en présence d'un animal.</li>
<li><strong>Les moustiques</strong> laissent des piqûres isolées et on les entend la nuit.</li>
<li><strong>Les acariens</strong> sont invisibles à l'œil nu et ne piquent pas.</li>
<li><strong>Les réactions cutanées</strong> (allergie, urticaire) peuvent imiter des piqûres : en l'absence de tout autre signe, une détection canine lève le doute.</li>
</ul>
<p>Les punaises de lit ne transmettent pas de maladie, mais les démangeaisons et le manque de sommeil peuvent être pénibles : parlez-en à votre médecin ou à votre pharmacien si besoin. Ensuite, suivez <a href="/que-faire-punaises-de-lit.html">les bons gestes en attendant le professionnel</a>.</p>''')

# 4. QUE FAIRE
guide('que-faire-punaises-de-lit.html',
"Punaises de lit : que faire en attendant le professionnel ?",
"Vous avez des punaises de lit ? Les bons gestes dès le premier jour (lavage à 60 °C, congélation, aspirateur) et les erreurs qui aggravent l'infestation.",
"Punaises de lit : que faire en attendant le professionnel",
"Que faire en attendant le pro",
'''<p class="intro">Les bons gestes des premiers jours limitent la propagation et rendent le traitement plus efficace. Les mauvais réflexes, eux, dispersent les punaises dans tout le logement.</p>
<h2>Les bons gestes</h2>
<ol>
<li><strong>Laver à 60 °C minimum</strong> les draps, housses, pyjamas et vêtements proches du lit.</li>
<li><strong>Passer au sèche-linge</strong> au moins 30 minutes en position chaude ce qui ne se lave pas à 60 °C.</li>
<li><strong>Congeler</strong> les petits objets et textiles fragiles pendant 72 heures dans un sac fermé.</li>
<li><strong>Aspirer</strong> le matelas, le sommier, les plinthes et le sol, puis jeter le sac immédiatement dans un sac plastique fermé, à l'extérieur.</li>
<li><strong>Isoler le linge propre</strong> dans des sacs fermés jusqu'à la fin du traitement.</li>
<li><strong>Prévenir</strong> votre propriétaire ou votre syndic si vous êtes en immeuble, par écrit et avec photos.</li>
<li><strong>Faire établir un diagnostic</strong> par un professionnel certifié.</li>
</ol>
<h2>Les erreurs à éviter</h2>
<ul>
<li><strong>Dormir dans une autre pièce</strong> : les punaises vous suivent et colonisent la nouvelle pièce.</li>
<li><strong>Utiliser des insecticides grand public</strong> (bombes, fumigènes) : ils sont peu efficaces sur les punaises et les poussent à se disperser.</li>
<li><strong>Jeter son matelas ou ses meubles dans la rue</strong> sans les emballer : vous risquez de contaminer d'autres logements, et le traitement permet souvent de les garder.</li>
<li><strong>Déplacer des affaires</strong> chez des proches sans les avoir lavées ou congelées.</li>
</ul>
<h2>Préparer le passage du professionnel</h2>
<p>L'entreprise vous donnera une liste précise. En général : dégager le tour des lits et les plinthes, laver le linge, vider les tables de nuit, et ne pas faire le ménage à fond juste avant, pour laisser les traces visibles au diagnostic.</p>
<h2>Les ressources officielles</h2>
<p>Le site du gouvernement <a href="https://stop-punaises.gouv.fr/" rel="noopener">stop-punaises.gouv.fr</a> et le numéro national d'information <strong>0806 706 806</strong> (prix d'un appel local) donnent des conseils gratuits. Pour le traitement lui-même, faites appel à une entreprise titulaire du certificat Certibiocide.</p>''')

# 5. LOCATAIRE
guide('punaises-de-lit-locataire-proprietaire.html',
"Punaises de lit : locataire ou propriétaire, qui paie le traitement ?",
"Punaises de lit en location à Toulouse : ce que dit la loi (loi de 1989, loi ELAN), qui paie le traitement, les exceptions et les démarches pour le locataire.",
"Punaises de lit en location : qui paie le traitement ?",
"Locataire ou propriétaire",
'''<p class="intro">En location, le traitement contre les punaises de lit est en principe à la charge du propriétaire. La loi prévoit toutefois des exceptions. Voici les règles et les démarches à connaître.</p>
<h2>Ce que dit la loi</h2>
<p>Depuis la loi ELAN de 2018, l'article 6 de la loi du 6 juillet 1989 impose au bailleur de remettre au locataire un logement décent <strong>exempt de toute infestation d'espèces nuisibles et parasites</strong>. Les punaises de lit en font partie. Le propriétaire doit donc, en règle générale, faire traiter le logement et en supporter le coût.</p>
<h2>Les cas où le locataire peut devoir payer</h2>
<p>Le propriétaire peut demander au locataire de prendre en charge le traitement s'il prouve que celui-ci est responsable de l'infestation : par exemple des punaises rapportées dans des meubles achetés d'occasion, un signalement très tardif qui a laissé l'infestation s'étendre, ou le refus de laisser intervenir l'entreprise. C'est au propriétaire d'apporter cette preuve.</p>
<h2>En copropriété</h2>
<p>Si l'infestation touche plusieurs logements ou vient des parties communes, le syndic doit être prévenu pour organiser un traitement coordonné. Traiter un seul appartement quand les voisins sont infestés conduit presque toujours à une réinfestation. Voir notre guide <a href="/punaises-de-lit-copropriete-syndic.html">punaises de lit en copropriété</a>.</p>
<h2>Les démarches pour le locataire</h2>
<ol>
<li>Prévenir le propriétaire ou l'agence <strong>par écrit</strong> (email puis lettre recommandée), avec photos et date des premiers signes.</li>
<li>Faire constater l'infestation par un professionnel, idéalement avec un diagnostic écrit.</li>
<li>Demander au propriétaire de faire intervenir une entreprise dans un délai raisonnable.</li>
<li>Conserver toutes les factures et échanges.</li>
<li>Faciliter l'accès et suivre les consignes de préparation.</li>
</ol>
<p>En cas de blocage, l'ADIL de Haute-Garonne informe gratuitement locataires et propriétaires sur leurs droits.</p>
<h2>Vous êtes propriétaire</h2>
<p>Agissez vite : une infestation traitée tôt coûte beaucoup moins cher. Faites intervenir une entreprise certifiée, informez le syndic si besoin, et conservez les justificatifs. Un traitement réalisé dans les règles protège aussi vos relations avec le locataire.</p>
<p class="note">Cette page donne une information générale et ne remplace pas un conseil juridique personnalisé.</p>''')

# 6. ETUDIANTS (2026-10-01)
guide('punaises-de-lit-etudiants-toulouse.html',
"Punaises de lit étudiant à Toulouse : résidence Crous, colocation",
"Étudiant à Toulouse avec des punaises de lit ? Que faire en résidence Crous, en studio ou en colocation, qui paie le traitement et à qui demander de l'aide gratuitement.",
"Punaises de lit et étudiants à Toulouse : que faire et qui paie ?",
"Étudiants à Toulouse",
'''<p class="intro">Toulouse compte plus de 110 000 étudiants inscrits dans les établissements du site universitaire toulousain, dont environ 90 % dans la métropole. À chaque rentrée, les déménagements, les meubles d'occasion et les retours de vacances favorisent le transport involontaire de punaises de lit. Voici quoi faire selon que vous logez en résidence Crous, en studio loué ou en colocation.</p>
<h2>Pourquoi les étudiants sont souvent concernés</h2>
<ul>
<li><strong>Les déménagements fréquents</strong> : cartons, matelas et valises passent d'un logement à l'autre.</li>
<li><strong>Le mobilier d'occasion</strong> : un sommier ou un canapé récupéré peut abriter des punaises et des œufs invisibles.</li>
<li><strong>Les logements collectifs</strong> : résidences et colocations multiplient les allers et venues, et une infestation peut passer d'une chambre à l'autre par les gaines et les plinthes.</li>
</ul>
<p>Avoir des punaises de lit n'a rien à voir avec l'hygiène : elles se nourrissent de sang, pas de saleté. Il n'y a aucune honte à le signaler, et plus vous le faites tôt, plus le traitement est simple.</p>
<h2>Vous logez en résidence Crous</h2>
<p>Le règlement intérieur des résidences universitaires du Crous de Toulouse (édition 2025-2026) est clair : si vous constatez la présence de nuisibles, notamment de punaises de lit, vous devez <strong>en informer la résidence sans délai</strong>. Le guide du résident demande de le signaler à l'accueil de la résidence et de <strong>ne pas utiliser d'insecticide</strong>, mais de suivre le protocole interne.</p>
<p><strong>Qui paie ?</strong> Selon ce même règlement, les frais sont engagés par le Crous. Ils ne peuvent être facturés au résident qu'en cas de non-signalement de l'infestation ou de non-respect du protocole de désinsectisation. Autrement dit : signaler vite et suivre les consignes vous protège.</p>
<ol>
<li>Prévenez l'accueil de votre résidence dès les premiers signes (piqûres, taches noires sur le matelas, insecte vu).</li>
<li>Gardez une trace écrite de votre signalement (email, photo datée).</li>
<li>Suivez le protocole qu'on vous remet : lavage du linge, sacs fermés, accès à la chambre pour l'entreprise.</li>
<li>Ne déménagez pas vos affaires chez un ami ou chez vos parents avant traitement : vous risquez d'y emmener les punaises.</li>
</ol>
<h2>Vous louez un studio ou une chambre (meublé ou vide)</h2>
<p>Les règles sont celles de toute location : le bailleur doit fournir un logement décent, <strong>exempt de toute infestation d'espèces nuisibles et parasites</strong> (article 6 de la loi du 6 juillet 1989, modifié par la loi ELAN de 2018). Le traitement est donc en principe à sa charge, que le logement soit meublé ou non. Il peut demander au locataire d'en supporter le coût s'il prouve que celui-ci est à l'origine de l'infestation, par exemple avec un meuble d'occasion infesté.</p>
<p>Prévenez votre propriétaire ou l'agence par écrit, avec photos et dates, et demandez une intervention rapide. Le détail des démarches figure dans notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire : qui paie ?</a></p>
<h2>Vous êtes en colocation</h2>
<p>En colocation, les punaises ne restent jamais dans une seule chambre très longtemps. Quelques règles de bon sens :</p>
<ul>
<li><strong>Prévenez tout de suite vos colocataires</strong>, même si vous êtes le seul à être piqué : certaines personnes ne réagissent pas aux piqûres.</li>
<li><strong>Faites un signalement commun</strong> au propriétaire ou à l'agence, par écrit.</li>
<li><strong>Faites traiter tout le logement en même temps</strong> : traiter une seule chambre conduit presque toujours à une réinfestation.</li>
<li><strong>Appliquez tous le même protocole</strong> : linge lavé à 60 °C, affaires en sacs fermés, pas de déplacement d'affaires entre les chambres.</li>
</ul>
<p>Si un désaccord apparaît sur la prise en charge entre colocataires ou avec le bailleur, l'ADIL de Haute-Garonne peut vous informer gratuitement sur votre situation précise.</p>
<h2>Avant d'emménager : les réflexes qui évitent les ennuis</h2>
<ul>
<li><strong>À l'état des lieux d'entrée</strong>, inspectez le matelas, le sommier et les plinthes avec une lampe. Notez et photographiez toute tache suspecte.</li>
<li><strong>Meubles et vêtements d'occasion</strong> : examinez-les avant de les rentrer. Le site officiel stop-punaises.gouv.fr recommande de laver les textiles à 60 °C minimum ou de les passer au sèche-linge chaud au moins 30 minutes.</li>
<li><strong>Au retour de voyage</strong>, ne posez pas votre valise sur le lit, inspectez vos affaires et passez l'aspirateur dans la valise.</li>
</ul>
<h2>Les aides et contacts gratuits à Toulouse</h2>
<ul>
<li><strong>ADIL de Haute-Garonne (ADIL 31)</strong> : 4 rue Furgole, 31000 Toulouse, 05 61 22 46 22. Conseil juridique gratuit et neutre sur vos droits de locataire.</li>
<li><strong>Numéro national d'information</strong> : 0806 706 806 (prix d'un appel local), et le site <a href="https://stop-punaises.gouv.fr/" rel="noopener">stop-punaises.gouv.fr</a>.</li>
<li><strong>Votre résidence Crous</strong> : l'accueil de votre résidence pour tout signalement.</li>
<li><strong>Votre médecin ou votre pharmacien</strong> si les piqûres vous gênent beaucoup ou provoquent une réaction importante.</li>
</ul>
<p>Pour un premier tri, consultez aussi <a href="/reconnaitre-punaises-de-lit.html">comment reconnaître les punaises de lit</a> et <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a>.</p>
<p class="note">Sources consultées le 1er octobre 2026 : règlement intérieur des résidences et guide du résident du Crous de Toulouse, document de caractérisation du site universitaire de Toulouse (Université de Toulouse, février 2025, effectifs 2023-2024), stop-punaises.gouv.fr, ANIL. Cette page donne une information générale et ne remplace pas un conseil juridique personnalisé.</p>''',
faq=[("Je suis en résidence Crous à Toulouse : qui paie le traitement contre les punaises de lit ?","D'après le règlement intérieur des résidences du Crous de Toulouse, les frais de désinsectisation sont engagés par le Crous. Ils ne peuvent être facturés au résident qu'en cas de non-signalement de l'infestation ou de non-respect du protocole. Signalez donc le problème à l'accueil sans attendre."),
("Puis-je utiliser un insecticide dans ma chambre ?","Non, c'est déconseillé. Le Crous demande de ne pas utiliser d'insecticide et de suivre le protocole de la résidence. Les produits grand public sont peu efficaces sur les punaises de lit et peuvent les disperser."),
("En colocation, faut-il traiter tout l'appartement ?","Oui, c'est fortement recommandé. Les punaises se déplacent d'une pièce à l'autre et traiter une seule chambre mène presque toujours à une réinfestation. Signalez le problème ensemble au bailleur, par écrit."),
("Je loue un studio meublé : le propriétaire doit-il payer ?","En principe oui. Le bailleur doit fournir un logement exempt de nuisibles et de parasites, meublé ou non. Il ne peut vous faire payer que s'il prouve que vous êtes à l'origine de l'infestation.")],
date='2026-10-01')
# 7. DUREE (2026-10-05)
guide('combien-de-temps-se-debarrasser-punaises-de-lit.html',
"Combien de temps pour se débarrasser des punaises de lit ?",
"Combien de temps faut-il pour se débarrasser des punaises de lit ? Nombre de passages, intervalle de 15 jours, surveillance après traitement : le calendrier réaliste et ce qui le rallonge.",
"Combien de temps faut-il pour se débarrasser des punaises de lit ?",
"Durée d'un traitement",
'''<p class="intro">On aimerait que tout soit réglé en une journée. En pratique, venir à bout des punaises de lit prend plutôt quelques semaines, puis un ou deux mois de surveillance. La raison est simple : il faut atteindre les insectes qui sortent des œufs après le premier passage. Voici le calendrier réaliste, étape par étape, et ce qui peut le raccourcir ou le rallonger.</p>
<h2>La réponse courte</h2>
<ul>
<li><strong>Un traitement chimique se fait en au moins 2 passages, parfois 3</strong>, espacés d'environ 15 jours (recommandation du rapport national « Punaises de lit en France », CNEV, 2015).</li>
<li><strong>Il faut ensuite surveiller 1 à 2 mois</strong> : c'est l'absence durable de nouvelles piqûres et de nouvelles traces sur cette période qui permet de considérer l'infestation comme éliminée (même source).</li>
<li><strong>Au total, comptez donc en général entre un mois et demi et trois mois</strong> entre le premier passage et la fin de la surveillance, selon le nombre de passages et le niveau d'infestation.</li>
</ul>
<h2>Pourquoi un seul passage ne suffit presque jamais</h2>
<p>Une femelle pond plusieurs œufs par jour, environ 200 au cours de sa vie, et les œufs mettent <strong>entre 6 et 17 jours à éclore</strong> (Santé Canada). Or les œufs, collés dans les recoins, sont beaucoup plus difficiles à atteindre que les insectes. Le rapport du CNEV le résume ainsi : la désinsectisation chimique doit être pratiquée au moins deux fois, avec 15 jours d'intervalle, pour tuer les jeunes issus des œufs.</p>
<p>Le deuxième passage n'est donc pas un signe d'échec : il est prévu dès le départ. Méfiez-vous d'une offre qui promet de tout régler en une seule application d'insecticide sans visite de contrôle.</p>
<h2>Le calendrier type d'un traitement</h2>
<ol>
<li><strong>Avant l'intervention</strong> : le professionnel fait un premier échange, souvent par téléphone, et vous remet les consignes de préparation du logement (stop-punaises.gouv.fr). Un diagnostic, visuel ou avec un chien détecteur, permet de délimiter les pièces touchées.</li>
<li><strong>Jour 0, premier passage</strong> : traitement des zones infestées (literie, sommier, plinthes, meubles proches du lit).</li>
<li><strong>Environ 15 jours plus tard, deuxième passage</strong> : il vise les jeunes punaises sorties des œufs entre-temps.</li>
<li><strong>Si besoin, un troisième passage</strong> environ 15 jours après, quand l'infestation était importante ou que des signes persistent.</li>
<li><strong>Puis 1 à 2 mois de surveillance</strong> : vous vérifiez régulièrement le matelas et les coutures, et vous signalez à l'entreprise toute nouvelle piqûre ou trace.</li>
</ol>
<p>Les méthodes non chimiques (vapeur sèche, chaleur, froid) suivent des protocoles qui varient d'une entreprise à l'autre. Dans tous les cas, demandez que le devis précise <strong>le nombre de passages prévus, leur intervalle et la visite de contrôle</strong>.</p>
<h2>Ce qui rallonge la durée</h2>
<ul>
<li><strong>Attendre avant d'agir</strong> : chaque semaine compte, puisque de nouvelles générations apparaissent en continu.</li>
<li><strong>Une préparation incomplète</strong> : linge non lavé, affaires laissées en vrac au sol, pièces inaccessibles le jour du passage.</li>
<li><strong>Déplacer ses affaires</strong> dans une autre pièce ou chez des proches avant le traitement : on déplace aussi les punaises.</li>
<li><strong>Traiter une seule pièce</strong> ou un seul logement d'un immeuble touché : la réinfestation vient alors des pièces ou des voisins non traités.</li>
<li><strong>Les insecticides grand public</strong> utilisés en amont, qui sont peu efficaces sur les punaises et peuvent les disperser.</li>
</ul>
<h2>Partir quelques semaines ne règle rien</h2>
<p>Laisser le logement vide pour « affamer » les punaises ne fonctionne pas : elles peuvent survivre plusieurs mois sans se nourrir. Le rapport du CNEV cite jusqu'à 135 jours à 22 °C et 277 jours à 18 °C, et Santé Canada évoque jusqu'à 18 mois dans certaines conditions. À votre retour, elles seront toujours là.</p>
<h2>Ce que vous pouvez faire pour accélérer</h2>
<ul>
<li><strong>Linge et textiles</strong> : lavage en machine à 60 °C ou plus, ou au moins 30 minutes au sèche-linge à chaud (stop-punaises.gouv.fr).</li>
<li><strong>Petits objets non lavables</strong> : au congélateur dans un sac fermé pendant 72 heures (stop-punaises.gouv.fr).</li>
<li><strong>Recoins et tissus d'ameublement</strong> : appareil à vapeur sèche d'au moins 120 °C (DGCCRF), puis aspirateur, sac jeté dans un sac fermé.</li>
<li><strong>Respecter à la lettre les consignes</strong> de l'entreprise avant et après chaque passage.</li>
</ul>
<p>Les gestes à faire dès le premier jour sont détaillés dans notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a>.</p>
<h2>Comment savoir que c'est vraiment fini ?</h2>
<p>On considère l'infestation éliminée quand il n'y a plus de nouvelles piqûres ni de nouvelles traces pendant 1 à 2 mois après le dernier passage. Attention : certaines personnes ne réagissent pas aux piqûres. Inspectez donc aussi le matelas, les coutures et le sommier à la lampe. En cas de doute, une détection canine permet de contrôler le logement (voir notre guide sur la <a href="/detection-canine-punaises-de-lit-toulouse.html">détection canine à Toulouse</a>).</p>
<h2>Bien choisir l'entreprise pour ne pas perdre de temps</h2>
<p>Pour un traitement insecticide, vérifiez que l'entreprise dispose d'un certificat <strong>Certibiocide</strong> en cours de validité. Comparez au moins deux devis, et ne payez rien tant que la prestation n'a pas été réalisée (DGCCRF). Les fourchettes de prix pratiquées sont présentées dans notre guide <a href="/prix-traitement-punaises-de-lit-toulouse.html">prix d'un traitement à Toulouse</a>.</p>
<p class="note">Sources consultées le 5 octobre 2026 : rapport « Punaises de lit en France : état des lieux et recommandations » (Centre national d'expertise sur les vecteurs, septembre 2015, publié par l'Anses), stop-punaises.gouv.fr, Santé Canada (« Punaises de lit : à quoi ressemblent-elles ? »), DGCCRF (« Se débarrasser des punaises de lit : comparez les devis »). Durées indicatives : seul le diagnostic d'un professionnel permet d'établir le protocole adapté à votre logement.</p>''',
faq=[("Combien de passages faut-il pour éliminer les punaises de lit ?","Pour un traitement chimique, au moins deux passages, parfois trois, espacés d'environ 15 jours. Le deuxième passage sert à éliminer les jeunes punaises sorties des œufs après le premier."),
("Combien de temps après le traitement les punaises disparaissent-elles ?","Elles diminuent dès le premier passage, mais il faut attendre la fin des passages puis 1 à 2 mois sans nouvelle piqûre ni nouvelle trace pour considérer l'infestation comme éliminée."),
("Peut-on dormir dans son lit pendant le traitement ?","Suivez les consignes de l'entreprise, qui indique le délai avant de réoccuper les pièces traitées. Évitez surtout d'aller dormir dans une autre pièce ou chez des proches : vous risquez d'y transporter les punaises."),
("Si je pars en vacances un mois, les punaises vont-elles mourir de faim ?","Non. Les punaises de lit peuvent survivre plusieurs mois sans se nourrir, jusqu'à 135 jours à 22 °C d'après le rapport national de 2015, et parfois bien plus. Un traitement reste nécessaire.")],
date='2026-10-05')
# 8. MATELAS (2026-10-08)
guide('faut-il-jeter-matelas-punaises-de-lit.html',
"Punaises de lit : faut-il jeter son matelas ?",
"Punaises de lit : faut-il jeter son matelas ? Dans la plupart des cas, non. Traitement, housse intégrale, et si vous le jetez quand même : comment l'emballer et où le déposer à Toulouse.",
"Punaises de lit : faut-il jeter son matelas ?",
"Faut-il jeter son matelas ?",
'''<p class="intro">Quand on découvre des punaises de lit, le premier réflexe est souvent de sortir le matelas sur le trottoir. C'est rarement la bonne idée. Dans la plupart des cas, le matelas se traite et se protège. Le jeter ne règle pas l'infestation, et mal le jeter peut la propager dans tout l'immeuble. Voici comment décider, et comment faire proprement si vous devez vraiment vous en séparer.</p>
<h2>La réponse courte</h2>
<ul>
<li><strong>En général, non</strong> : les documents des autorités sanitaires (ARS Île-de-France, stop-punaises.gouv.fr) recommandent de traiter le matelas (aspiration, vapeur) plutôt que de le jeter.</li>
<li><strong>Jeter le matelas ne suffit pas</strong> : les punaises se cachent aussi dans le sommier, la tête de lit, les plinthes et les meubles proches. Un matelas neuf posé dans un logement non traité sera recolonisé.</li>
<li><strong>Si vous le jetez</strong>, faites-le après ou pendant le traitement, emballé hermétiquement, rendu inutilisable, et jamais déposé sur le palier ou dans la rue.</li>
</ul>
<h2>Pourquoi jeter le matelas n'est pas la solution</h2>
<p>Les punaises de lit ne vivent pas seulement dans le matelas. Elles se logent dans les coutures, mais aussi dans les fentes du sommier, les lattes, les cadres de lit, les prises et les plinthes. Retirer le matelas laisse donc en place une bonne partie de la population.</p>
<p>Elles peuvent en outre survivre longtemps sans se nourrir : jusqu'à 135 jours à 22 °C selon le rapport national « Punaises de lit en France » (CNEV, 2015). Un lit neuf acheté avant que le logement soit traité risque d'être infesté en quelques jours, et la dépense est perdue.</p>
<p>Enfin, transporter un matelas non emballé dans la cage d'escalier ou l'ascenseur peut semer des punaises chez les voisins. C'est l'une des raisons pour lesquelles les autorités demandent de <strong>ne pas abandonner d'objets potentiellement infestés dans la rue ou sur le palier</strong> (ARS Île-de-France).</p>
<h2>Comment traiter un matelas infesté</h2>
<ol>
<li><strong>Aspirer minutieusement les deux faces</strong>, en insistant sur les coutures, les passepoils et les poignées. L'ARS Île-de-France recommande de renouveler l'aspiration régulièrement pendant une dizaine de jours. Fermez ensuite le sac de l'aspirateur avec du ruban adhésif et jetez-le dans un sac poubelle fermé, à la poubelle extérieure (stop-punaises.gouv.fr).</li>
<li><strong>Passer le matelas à la vapeur sèche</strong> : la vapeur entre 120 °C et 180 °C tue immédiatement les œufs et les larves qu'elle atteint (protocole d'auto-traitement de stop-punaises.gouv.fr). Passez lentement, à quelques centimètres de la surface.</li>
<li><strong>Laver tout le linge de lit à 60 °C minimum</strong>, cycle long, puis au sèche-linge à chaud au moins 30 minutes si possible (stop-punaises.gouv.fr).</li>
<li><strong>Traiter aussi le sommier et le cadre de lit</strong>, et faire intervenir un professionnel si l'infestation est installée : un traitement chimique se fait en au moins deux passages espacés d'environ 15 jours (CNEV, 2015).</li>
</ol>
<p>Le détail du calendrier est expliqué dans notre guide <a href="/combien-de-temps-se-debarrasser-punaises-de-lit.html">combien de temps pour se débarrasser des punaises de lit</a>.</p>
<h2>La housse intégrale : utile, mais pas un traitement</h2>
<p>Une housse anti-punaises enveloppe le matelas sur ses six faces et se ferme par une glissière. Posée sur un matelas infesté, elle enferme les insectes présents et les coupe du dormeur. Posée sur un matelas sain, elle les empêche de s'installer dans les coutures.</p>
<ul>
<li><strong>Fermeture</strong> : Santé Canada conseille de recouvrir la fermeture éclair de ruban adhésif, car les punaises peuvent se faufiler à travers.</li>
<li><strong>Durée</strong> : gardez le matelas recouvert pendant un an (Santé Canada), sans ouvrir la housse pour la laver.</li>
<li><strong>Intégrité</strong> : la protection ne fonctionne que tant que la housse est intacte, sans trou ni déchirure.</li>
<li><strong>Limite</strong> : la housse ne protège ni le sommier, ni la tête de lit, ni le reste de la pièce. Elle complète le traitement, elle ne le remplace pas.</li>
</ul>
<h2>Quand jeter le matelas peut se justifier</h2>
<p>Un matelas très abîmé (déchiré, éventré, coutures ouvertes) ne peut plus être protégé correctement par une housse, et la vapeur n'atteint pas l'intérieur. Si le matelas était de toute façon en fin de vie, le remplacer peut être raisonnable. Demandez l'avis de l'entreprise qui intervient : c'est elle qui voit l'état réel de la literie.</p>
<h2>Si vous le jetez : la bonne méthode</h2>
<ol>
<li><strong>Emballer hermétiquement</strong> le matelas dans du film plastique ou une housse fermée <strong>avant</strong> de le sortir de la chambre (ARS Île-de-France, Ville et Eurométropole de Strasbourg).</li>
<li><strong>Le rendre inutilisable</strong>, par exemple en le lacérant ou en le marquant à la peinture, pour que personne ne le récupère (document de la Ville et de l'Eurométropole de Strasbourg soutenu par l'ARS Grand Est).</li>
<li><strong>Ne pas le déposer sur le palier ou dans la rue</strong>, ne pas le vendre, ne pas le donner.</li>
<li><strong>L'apporter directement en déchèterie</strong> et prévenir les agents de l'infestation, ou passer par la collecte des encombrants de votre commune (en cas de doute, la mairie indique la marche à suivre, rappelle l'ARS Île-de-France).</li>
</ol>
<h2>Où déposer un matelas à Toulouse</h2>
<p>Toulouse Métropole propose une <strong>collecte des encombrants sur rendez-vous</strong>, avec une démarche en ligne sur le site metropole.toulouse.fr, ainsi qu'un réseau de déchèteries. Vérifiez les conditions à jour sur le site de la Métropole avant de prendre rendez-vous, et signalez que le matelas est emballé à cause de punaises de lit.</p>
<p>Si vous achetez un matelas neuf, le vendeur est en principe tenu de reprendre gratuitement l'ancien depuis le 1er janvier 2022 (loi antigaspillage, rappel de Que Choisir, juin 2022), sauf petits vendeurs exonérés. Prévenez-le de l'infestation avant l'enlèvement et remettez-lui le matelas emballé.</p>
<h2>Et le sommier, le canapé, les meubles ?</h2>
<p>La même logique s'applique : on traite d'abord, on ne jette qu'en dernier recours, et toujours emballé. Pour les petits objets qui ne se lavent pas, le congélateur fonctionne : 5 jours à -18 °C dans une boîte fermée (stop-punaises.gouv.fr). Pour la suite des gestes à faire, consultez notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a>.</p>
<p class="note">Sources consultées le 8 octobre 2026 : protocole d'auto-traitement de stop-punaises.gouv.fr ; brochure « Punaises de lit » de l'ARS Île-de-France (2019) ; « Stop aux punaises de lit ! », Ville et Eurométropole de Strasbourg, contrat local de santé soutenu par l'ARS Grand Est ; Santé Canada (« Punaises de lit : comment s'assurer qu'elles ne reviendront pas ? ») ; rapport « Punaises de lit en France » (CNEV, 2015, publié par l'Anses) ; Que Choisir (5 juin 2022) ; Toulouse Métropole (collecte des encombrants). Seul le diagnostic d'un professionnel permet de juger l'état de votre literie.</p>''',
faq=[("Faut-il jeter son matelas quand on a des punaises de lit ?","Dans la plupart des cas, non. Le matelas se traite (aspiration, vapeur sèche entre 120 et 180 °C) puis se protège avec une housse intégrale fermée. Le jeter ne règle pas l'infestation, car les punaises se cachent aussi dans le sommier, le cadre de lit et la pièce."),
("Une housse anti-punaises suffit-elle ?","Non. Elle enferme les punaises présentes dans le matelas et empêche de nouvelles de s'y installer, mais elle ne protège pas le sommier, la tête de lit ni le reste de la pièce. Elle complète le traitement. Santé Canada conseille de la garder fermée pendant un an."),
("Comment jeter un matelas infesté sans contaminer l'immeuble ?","Emballez-le hermétiquement dans du film plastique avant de le sortir de la chambre, rendez-le inutilisable (lacéré ou marqué à la peinture), puis apportez-le en déchèterie en prévenant les agents, ou passez par la collecte des encombrants. Ne le laissez jamais sur le palier ou dans la rue."),
("Faut-il acheter un nouveau matelas tout de suite ?","Mieux vaut attendre que le logement soit traité. Un matelas neuf installé dans une pièce encore infestée peut être recolonisé en quelques jours, car les punaises survivent des mois sans se nourrir.")],
date='2026-10-08')
guide('vapeur-seche-punaises-de-lit.html',
"Vapeur sèche contre les punaises de lit : efficacité, limites, prix",
"Traitement des punaises de lit à la vapeur sèche : comment ça marche, ce que dit l'Anses, les limites de la méthode, la bonne technique et les prix d'un professionnel à Toulouse.",
"Vapeur sèche contre les punaises de lit : principe, limites et prix",
"Traitement à la vapeur sèche",
'''<p class="intro">La vapeur sèche est l'une des méthodes les plus utilisées contre les punaises de lit, par les professionnels comme par les particuliers. Elle ne laisse pas de résidu chimique et tue les insectes et les œufs qu'elle touche. Mais elle ne touche que ce qu'elle atteint : c'est sa force et sa limite. Voici ce qu'en disent les autorités sanitaires, comment bien l'utiliser et ce que coûte une intervention.</p>
<h2>La réponse courte</h2>
<ul>
<li><strong>Efficace au contact</strong> : l'Anses classe la vapeur parmi les méthodes à efficacité « élevée », avec un risque pour la santé jugé négligeable (avis de juillet 2023).</li>
<li><strong>Limitée à ce qu'elle touche</strong> : il est difficile d'atteindre toutes les cachettes d'une pièce, et une punaise que la vapeur n'atteint pas survit.</li>
<li><strong>Rarement suffisante seule</strong> : selon l'Anses, aucune méthode ne suffit à elle seule. La vapeur s'intègre dans un traitement complet (aspiration, lavage du linge, parfois insecticide, contrôle).</li>
<li><strong>Prix</strong> : comptez en général de 350 à 1 300 € pour un logement traité par un professionnel, selon la surface et l'infestation.</li>
</ul>
<h2>Comment agit la vapeur sèche</h2>
<p>Un appareil à vapeur sèche produit une vapeur très chaude et peu chargée en eau. Le protocole d'auto-traitement de stop-punaises.gouv.fr indique une température <strong>entre 120 °C et 180 °C</strong>, qui permet d'éliminer immédiatement les œufs et les larves touchés. Le guide de l'université du Tennessee (Extension, 2014) rappelle que tous les stades de la punaise meurent en moins d'une minute au-delà d'environ 49 °C (120 °F) : la vapeur agit donc par simple choc thermique.</p>
<p>Le mot « sèche » compte. Les appareils à vapeur sèche ou à faible humidité sont préférables parce qu'ils mouillent moins les matériaux et limitent le risque de moisissures (fiche HealthLinkBC n° 95, 2020). Un nettoyeur vapeur classique, qui détrempe le tissu, est moins adapté.</p>
<h2>Ce que dit l'Anses</h2>
<p>Dans son expertise « Les punaises de lit : impacts, prévention et lutte » (juillet 2023), l'Anses a évalué les différentes méthodes de lutte :</p>
<ul>
<li><strong>Vapeur</strong> : efficacité élevée, applicabilité moyenne, car il est difficile de cibler toutes les zones où les punaises se reposent. Le risque pour la santé est négligeable, avec une altération possible de l'objet traité.</li>
<li><strong>Chaleur sèche</strong> (traitement thermique de toute la pièce) : efficacité élevée également, mais réservée aux professionnels équipés.</li>
<li><strong>Insecticides</strong> : l'agence signale des résistances chez les punaises de lit et recommande de privilégier les méthodes non chimiques.</li>
</ul>
<p>Autrement dit, la vapeur est une bonne méthode à condition d'être appliquée méthodiquement, partout où les punaises peuvent se cacher.</p>
<h2>Les limites à connaître</h2>
<ul>
<li><strong>Pas d'effet rémanent</strong> : la vapeur tue sur le moment. Une punaise cachée ailleurs, ou qui éclot d'un œuf non atteint, n'est pas touchée après le passage. D'où l'intérêt de répéter le traitement et de surveiller.</li>
<li><strong>Profondeur limitée</strong> : selon l'université du Tennessee, la vapeur pénètre d'environ 2 cm dans un tissu et d'un peu plus de 5 cm dans une fente. Elle n'atteint pas le cœur d'un matelas épais ni l'intérieur des murs.</li>
<li><strong>Matériaux fragiles</strong> : bois vernis, cuir, certains tissus et revêtements peuvent être abîmés par la chaleur et l'humidité. Testez sur une zone cachée. N'approchez jamais la vapeur des prises électriques ou des appareils.</li>
<li><strong>Risque de brûlure</strong> : la vapeur dépasse 120 °C. Le protocole officiel le rappelle : attention aux brûlures, surtout en présence d'enfants ou d'animaux.</li>
</ul>
<h2>Bien utiliser la vapeur sèche</h2>
<ol>
<li><strong>Aspirer d'abord</strong> avec un aspirateur à sac, en insistant sur les coutures, plinthes et fissures. Fermez ensuite le sac avec du ruban adhésif et jetez-le dans un sac poubelle fermé, à la poubelle extérieure (stop-punaises.gouv.fr).</li>
<li><strong>Utiliser un appareil qui dépasse 120 °C</strong>, acheté ou loué (stop-punaises.gouv.fr).</li>
<li><strong>Passer lentement, à quelques centimètres de la surface</strong>. La fiche HealthLinkBC conseille d'aller aussi lentement que possible. L'université du Tennessee recommande un embout large (triangulaire) plutôt qu'une buse fine, dont le jet peut souffler les punaises avant de les tuer.</li>
<li><strong>Viser les cachettes</strong> : coutures et passepoils du matelas, sommier, cadre et tête de lit, canapé, plinthes, encadrements, intérieur des tiroirs et des armoires.</li>
<li><strong>Répéter</strong> : le protocole officiel prévoit de compter environ 15 jours pour une élimination complète et de refaire la vapeur si nécessaire. Si le logement reste infesté, faites appel à un professionnel.</li>
</ol>
<p>En complément, lavez le linge à 60 °C et séchez-le à chaud. Le calendrier complet est détaillé dans notre guide <a href="/combien-de-temps-se-debarrasser-punaises-de-lit.html">combien de temps pour se débarrasser des punaises de lit</a>, et les gestes du premier jour dans <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a>.</p>
<h2>Faire soi-même ou faire appel à un professionnel ?</h2>
<p>Pour quelques punaises repérées tôt dans un lit, une vapeur sèche bien menée, combinée à l'aspiration et au lavage, peut suffire. Dès que l'infestation touche plusieurs meubles ou plusieurs pièces, un professionnel est plus sûr : il dispose d'appareils puissants, connaît les cachettes et combine souvent la vapeur avec d'autres méthodes. S'il applique un insecticide, il doit détenir le certificat <strong>Certibiocide</strong>, une obligation rappelée par l'Anses.</p>
<h2>Combien coûte un traitement à la vapeur sèche ?</h2>
<p>Le prix dépend surtout de la surface et du nombre de passages. À titre indicatif, un comparatif mis à jour en avril 2026 (MesDépanneurs.fr) relève :</p>
<div class="table-scroll"><table>
<thead><tr><th>Surface traitée</th><th>Prix indicatif TTC</th></tr></thead>
<tbody>
<tr><td>Chambre d'environ 15 m²</td><td>180 à 240 €</td></tr>
<tr><td>Studio ou 2 petites pièces (30 m²)</td><td>360 à 480 €</td></tr>
<tr><td>T2 ou T3 (60 m²)</td><td>720 à 960 €</td></tr>
<tr><td>T4 ou maison (100 m²)</td><td>1 200 à 1 600 €</td></tr>
</tbody></table></div>
<p class="note">Fourchettes nationales indicatives. À Toulouse, la plupart des devis pour un logement se situent entre 350 et 1 300 €. Seul le devis établi après diagnostic fait foi : vérifiez qu'il précise le nombre de passages et la visite de contrôle.</p>
<p>Pour comparer avec les autres méthodes (chimique, détection canine, thermique), consultez notre guide <a href="/prix-traitement-punaises-de-lit-toulouse.html">prix d'un traitement à Toulouse</a>. Si vous êtes locataire, lisez aussi <a href="/punaises-de-lit-locataire-proprietaire.html">qui paie le traitement</a>.</p>
<p class="note">Sources consultées le 12 octobre 2026 : protocole d'auto-traitement de stop-punaises.gouv.fr ; Anses, avis et rapport « Les punaises de lit : impacts, prévention et lutte » (juillet 2023) ; University of Tennessee Extension, « Affordable Bed Bug Management? » (SP 761, 2014) ; HealthLinkBC, fiche « Les punaises de lit » n° 95 (juin 2020) ; MesDépanneurs.fr, prix d'un traitement contre les punaises de lit (mis à jour en avril 2026). Ce guide ne remplace pas le diagnostic d'un professionnel.</p>''',
faq=[("La vapeur sèche tue-t-elle les œufs de punaises de lit ?","Oui, au contact. Le protocole de stop-punaises.gouv.fr indique qu'une vapeur entre 120 et 180 °C élimine immédiatement les œufs et les larves touchés. Les œufs que la vapeur n'atteint pas survivent, d'où la nécessité de passer partout et de répéter le traitement."),
("La vapeur sèche suffit-elle à éliminer une infestation ?","Rarement seule. L'Anses juge la vapeur efficace, mais estime qu'aucune méthode ne suffit à elle seule. Elle se combine avec l'aspiration, le lavage du linge à 60 °C, la surveillance et, si besoin, l'intervention d'un professionnel."),
("Quelle température faut-il pour tuer les punaises de lit à la vapeur ?","Utilisez un appareil qui dépasse 120 °C, comme le recommande stop-punaises.gouv.fr. Passez lentement, à quelques centimètres de la surface, pour que la chaleur atteigne bien les insectes cachés dans les coutures et les fentes."),
("Combien coûte un traitement à la vapeur sèche à Toulouse ?","Comptez le plus souvent entre 350 et 1 300 € pour un logement, selon la surface et le niveau d'infestation. Pour une seule chambre d'environ 15 m², les fourchettes nationales relevées en 2026 vont de 180 à 240 €.")],
date='2026-10-12')
guide('punaises-de-lit-voyage-hotel.html',
"Punaises de lit à l'hôtel et au retour de voyage : que faire ?",
"Punaises de lit en voyage : inspecter la chambre d'hôtel, protéger sa valise, que faire si l'on en trouve, et les gestes au retour à Toulouse (lavage 60 °C, sèche-linge, congélation).",
"Punaises de lit en voyage et à l'hôtel : comment ne pas les ramener chez soi",
"Voyage et hôtel",
'''<p class="intro">Les punaises de lit ne volent pas et ne sautent pas : elles voyagent dans les bagages et les vêtements. Une nuit dans une chambre infestée suffit pour en ramener quelques-unes, et quelques-unes suffisent pour installer une infestation chez soi. Bonne nouvelle : des gestes simples, à l'hôtel puis au retour, réduisent fortement le risque. Voici ce que recommandent les autorités sanitaires.</p>
<h2>La réponse courte</h2>
<ul>
<li><strong>À l'arrivée</strong> : posez la valise dans la salle de bain ou sur un porte-bagages inspecté, jamais sur le lit, puis inspectez le matelas et la tête de lit.</li>
<li><strong>Pendant le séjour</strong> : gardez la valise fermée et le linge sale dans un sac fermé.</li>
<li><strong>Si vous en trouvez</strong> : photographiez, prévenez la réception et demandez une chambre éloignée, ou changez d'hôtel.</li>
<li><strong>Au retour</strong> : ouvrez la valise sur une surface dure, loin du lit, lavez tous les textiles à 60 °C ou passez-les au sèche-linge chaud au moins 30 minutes, puis aspirez la valise.</li>
</ul>
<h2>Avant de partir</h2>
<ul>
<li><strong>Prévoyez des grands sacs plastique refermables</strong> pour séparer vos affaires, et un sac fermé dédié au linge sale (Santé Canada).</li>
<li><strong>Préférez une valise rigide et claire</strong> : les punaises s'y voient mieux et s'y cachent moins que dans un sac en tissu foncé. À défaut, une valise en tissu peut être enveloppée dans un sac plastique blanc bien fermé (Santé Canada).</li>
<li><strong>N'emportez pas votre propre oreiller</strong>, qui peut servir de cachette (Santé Canada).</li>
<li><strong>Une petite lampe de poche</strong> (celle du téléphone suffit) aide à inspecter les coutures et les fentes.</li>
</ul>
<h2>En arrivant dans la chambre</h2>
<ol>
<li><strong>Laissez la valise dans la salle de bain</strong> (carrelage, baignoire) ou sur le porte-bagages après l'avoir examiné, y compris les sangles. L'ARS Nouvelle-Aquitaine conseille de ne poser les bagages ni par terre, ni sur le lit, ni dessous.</li>
<li><strong>Inspectez le lit</strong> : soulevez les coins du drap et du matelas, regardez les coutures et passepoils, le sommier, l'arrière de la tête de lit et le mur derrière. Cherchez des insectes bruns de 4 à 7 mm, des petits points noirs de 1 à 2 mm (déjections) ou des taches de sang sur les draps.</li>
<li><strong>Regardez aussi les fauteuils et le placard</strong>, en particulier les fentes et les recoins.</li>
</ol>
<p>Pour savoir à quoi ressemblent les insectes, les œufs et les traces, consultez notre guide <a href="/reconnaitre-punaises-de-lit.html">reconnaître les punaises de lit</a>.</p>
<h2>Pendant le séjour</h2>
<ul>
<li><strong>Gardez la valise fermée</strong> quand vous ne l'utilisez pas, et ne rangez pas vos vêtements dans l'armoire sans l'avoir examinée (ARS Nouvelle-Aquitaine).</li>
<li><strong>N'étalez pas vos affaires sur le lit</strong> et ne laissez ni chaussures ni sacs sous le lit (Santé Canada).</li>
<li><strong>Fermez le sac de linge sale.</strong> Une étude de l'université de Sheffield publiée dans <em>Scientific Reports</em> (2017) a montré qu'en l'absence de dormeur, les punaises de lit étaient deux fois plus nombreuses à se regrouper sur des sacs de linge porté que sur des sacs de linge propre. Les auteurs conseillent de garder le linge sale dans un sac fermé, surtout à l'hôtel.</li>
</ul>
<h2>Si vous trouvez des punaises de lit à l'hôtel</h2>
<ol>
<li><strong>Ne déballez rien de plus</strong> et sortez vos bagages du contact du lit et des tissus.</li>
<li><strong>Prenez des photos</strong> des insectes, des traces sur la literie et, le cas échéant, des piqûres. Gardez une trace écrite de vos échanges avec l'établissement.</li>
<li><strong>Prévenez la réception</strong> et demandez une autre chambre, éloignée de la chambre suspecte (Santé Canada), ou changez d'hôtel. Vous pouvez demander un geste commercial ou un remboursement ; en cas de litige, une association de consommateurs peut vous aider.</li>
<li><strong>Traitez vos affaires dès le retour</strong>, comme expliqué ci-dessous, même si vous n'avez pas été piqué.</li>
</ol>
<p>Les piqûres ne permettent pas à elles seules de conclure : tout le monde ne réagit pas, et les réactions peuvent apparaître plusieurs jours après. Selon l'ARS Auvergne-Rhône-Alpes, elles disparaissent en général d'elles-mêmes en une dizaine de jours. En cas de réaction importante ou de doute, demandez conseil à un pharmacien ou à un médecin.</p>
<h2>Au retour à la maison : les bons gestes</h2>
<ol>
<li><strong>Ouvrez la valise sur une surface dure</strong> (carrelage, baignoire, balcon, garage), loin du lit, du canapé et des tapis (Santé Canada, ARS Nouvelle-Aquitaine).</li>
<li><strong>Sortez tous les textiles directement dans un sac fermé</strong> jusqu'à la machine, qu'ils aient été portés ou non.</li>
<li><strong>Lavez à 60 °C</strong>, ou passez au sèche-linge en cycle chaud pendant au moins 30 minutes ce qui ne supporte pas ce lavage (ARS Nouvelle-Aquitaine, Santé Canada).</li>
<li><strong>Congelez ce qui ne se lave pas</strong> (petits objets, chaussures en tissu, peluches) : au moins 72 heures à -20 °C, dans un sac fermé (ARS Nouvelle-Aquitaine, ARS Auvergne-Rhône-Alpes). Un congélateur ménager qui n'atteint pas -20 °C ne garantit pas le résultat.</li>
<li><strong>Inspectez les trousses</strong> de toilette et de maquillage, la brosse à cheveux, les poches et les sacs à main.</li>
<li><strong>Aspirez la valise</strong>, coutures et poches comprises. Jetez aussitôt le sac de l'aspirateur dans un sac plastique bien fermé, à la poubelle extérieure, puis nettoyez le conduit. Pour un aspirateur sans sac, videz le réservoir de la même façon et lavez-le à l'eau chaude.</li>
<li><strong>Rangez la valise loin des chambres</strong> (cave, garage, placard d'entrée), idéalement dans un grand sac fermé.</li>
</ol>
<h2>Dans les semaines qui suivent</h2>
<p>Restez attentif pendant quelques semaines : piqûres alignées au réveil, petites taches noires ou de sang sur les draps, insectes dans les coutures du matelas. Au moindre signe, ne déplacez pas vos affaires dans d'autres pièces et suivez les étapes de notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a>. Plus le traitement commence tôt, plus il est court et moins il coûte : voir <a href="/combien-de-temps-se-debarrasser-punaises-de-lit.html">combien de temps pour s'en débarrasser</a> et <a href="/prix-traitement-punaises-de-lit-toulouse.html">les prix à Toulouse</a>. En cas de doute, une <a href="/detection-canine-punaises-de-lit-toulouse.html">détection canine</a> permet de confirmer ou d'écarter une infestation débutante.</p>
<p>Vous êtes étudiant et rentrez de vacances en résidence ou en colocation ? Les démarches propres aux logements étudiants sont détaillées dans notre guide <a href="/punaises-de-lit-etudiants-toulouse.html">étudiants à Toulouse</a>. Le numéro national d'information est le 0806 706 806 (prix d'un appel local), et le site officiel stop-punaises.gouv.fr.</p>
<p class="note">Sources consultées le 15 octobre 2026 : Santé Canada, « Punaises de lit : comment les éviter en voyage ? » ; ARS Nouvelle-Aquitaine, « Les punaises de lit, mieux se protéger et prévenir leur apparition » (août 2024) ; ARS Auvergne-Rhône-Alpes, dépliant « Punaises de lit » (mai 2024) ; W. Hentley et al., université de Sheffield, « Bed bug aggregation on dirty laundry: a mechanism for passive dispersal », <em>Scientific Reports</em> (septembre 2017). Ce guide ne remplace pas l'avis d'un professionnel de santé ou de la désinsectisation.</p>''',
faq=[("Comment savoir s'il y a des punaises de lit dans une chambre d'hôtel ?","Inspectez le lit avant de vous installer : soulevez les coins du drap et du matelas, regardez les coutures, le sommier et l'arrière de la tête de lit. Cherchez des insectes bruns de 4 à 7 mm, de petits points noirs (déjections) ou des taches de sang sur les draps. Vérifiez aussi les fauteuils et le placard."),
("Où poser sa valise à l'hôtel pour éviter les punaises de lit ?","Dans la salle de bain, sur le carrelage ou dans la baignoire, ou sur un porte-bagages que vous avez inspecté. Jamais sur le lit, sous le lit ou sur un fauteuil. Gardez-la fermée quand vous ne l'utilisez pas."),
("Que faire de ses vêtements au retour d'un voyage ?","Ouvrez la valise sur une surface dure, loin du lit, et mettez tous les textiles dans un sac fermé jusqu'à la machine, portés ou non. Lavez à 60 °C ou passez au sèche-linge chaud au moins 30 minutes. Ce qui ne se lave pas peut être congelé 72 heures à -20 °C."),
("Faut-il jeter sa valise après un séjour dans un hôtel infesté ?","Non, en général. Aspirez-la soigneusement, coutures et poches comprises, jetez le sac de l'aspirateur dans un sac fermé, et rangez la valise loin des chambres, idéalement dans un grand sac fermé. Surveillez ensuite votre logement quelques semaines.")],
date='2026-10-15')

guide('piqures-punaises-de-lit.html',
"Piqûres de punaises de lit : reconnaître, soulager, quand consulter",
"Piqûres de punaises de lit : à quoi elles ressemblent, combien de temps elles durent, comment soulager les démangeaisons et quand consulter un médecin ou un pharmacien. Sources officielles.",
"Piqûres de punaises de lit : comment les reconnaître et les soulager",
"Piqûres",
'''<p class="intro">Des boutons rouges qui grattent au réveil, parfois alignés sur le bras ou la jambe : c'est souvent ce qui met la puce à l'oreille. Mais une piqûre ne suffit pas à prouver la présence de punaises de lit, et l'inverse est vrai aussi. Voici ce que disent les autorités sanitaires pour reconnaître ces piqûres, les soulager et savoir quand demander un avis médical. Ce guide donne des informations générales : il ne remplace pas l'avis d'un médecin ou d'un pharmacien.</p>
<h2>La réponse courte</h2>
<ul>
<li><strong>À quoi elles ressemblent</strong> : de petits boutons rouges qui démangent, proches de piqûres de moustique, souvent groupés ou alignés par trois à cinq, sur les zones découvertes pendant la nuit (ARS Île-de-France).</li>
<li><strong>Quand elles apparaissent</strong> : souvent au réveil, mais la réaction peut survenir de quelques heures à 10 jours après la piqûre (Manuel MSD).</li>
<li><strong>Combien de temps elles durent</strong> : en général quelques jours, environ une semaine (gouvernement du Québec, Manuel MSD).</li>
<li><strong>Sont-elles dangereuses ?</strong> Les punaises de lit ne transmettent pas de maladie (Anses, ARS Île-de-France). Le risque principal vient du grattage, qui peut infecter la peau.</li>
<li><strong>Que faire</strong> : laver à l'eau et au savon, ne pas gratter, demander conseil à un pharmacien. Consulter si la réaction est forte ou étendue.</li>
</ul>
<h2>Reconnaître une piqûre de punaise de lit</h2>
<p>Les piqûres prennent le plus souvent la forme de <strong>papules rouges</strong> (petits reliefs) qui démangent, parfois avec un minuscule point au centre. Selon le Manuel MSD, elles peuvent aussi se limiter à de petits points, à des taches violacées ou, plus rarement, former des cloques.</p>
<ul>
<li><strong>Où ?</strong> Sur la peau exposée pendant le sommeil : bras, jambes, épaules, dos, cou ou visage (ARS Île-de-France, gouvernement du Québec).</li>
<li><strong>Comment ?</strong> Souvent plusieurs piqûres groupées ou alignées, par trois ou quatre selon l'Anses, par trois à cinq selon l'ARS Île-de-France. Cette disposition en ligne est l'indice le plus caractéristique.</li>
<li><strong>Quand ?</strong> Elles sont souvent découvertes au réveil. Les démangeaisons sont généralement plus fortes tôt le matin et diminuent dans la journée (gouvernement du Québec).</li>
</ul>
<h2>Pourquoi une piqûre ne suffit pas à conclure</h2>
<ul>
<li><strong>Elles ressemblent à d'autres piqûres.</strong> L'Anses rappelle qu'elles ressemblent à celles d'autres insectes, et le Manuel MSD indique que même un médecin peut avoir du mal à poser le diagnostic sur le seul aspect de la peau.</li>
<li><strong>Tout le monde ne réagit pas.</strong> Environ 30 % des personnes n'ont aucune réaction cutanée visible, ce qui peut laisser une infestation passer inaperçue pendant des semaines (ARS Île-de-France). Dans un même lit, une seule personne peut présenter des boutons (gouvernement du Québec).</li>
<li><strong>La réaction peut être tardive.</strong> Elle peut apparaître jusqu'à 10 jours après la piqûre (Manuel MSD) : des boutons au retour de voyage peuvent donc venir de l'hôtel.</li>
</ul>
<p>Pour confirmer, il faut trouver d'autres indices dans le logement : insectes bruns de 4 à 7 mm, petits points noirs (déjections) ou taches de sang sur les draps, mues dans les coutures du matelas. Notre guide <a href="/reconnaitre-punaises-de-lit.html">reconnaître les punaises de lit</a> détaille ces signes. En cas de doute persistant, une <a href="/detection-canine-punaises-de-lit-toulouse.html">détection canine</a> permet de trancher.</p>
<h2>Soulager les démangeaisons</h2>
<ol>
<li><strong>Lavez la peau</strong> à l'eau fraîche avec un savon doux non parfumé (gouvernement du Québec, ARS Île-de-France).</li>
<li><strong>Évitez de vous gratter</strong>, pour limiter le risque d'infection. Garder les ongles courts aide, surtout chez les enfants.</li>
<li><strong>Demandez conseil à votre pharmacien</strong> : il peut vous orienter vers une crème apaisante adaptée. Selon le Manuel MSD, un médecin peut prescrire une crème à base de corticoïdes et des antihistaminiques par voie orale si les démangeaisons sont importantes.</li>
<li><strong>Traitez le logement</strong> : soigner la peau ne règle rien si les punaises restent. Comme le rappelle l'ARS Île-de-France, seule leur élimination évite que les piqûres reviennent.</li>
</ol>
<p>Les marques disparaissent généralement seules en quelques jours si la peau n'est pas piquée à nouveau (gouvernement du Québec). L'ARS Auvergne-Rhône-Alpes parle d'une dizaine de jours.</p>
<h2>Quand consulter un médecin ou un pharmacien</h2>
<p>Le gouvernement du Québec et l'ARS Île-de-France recommandent de consulter dans les cas suivants :</p>
<ul>
<li>réaction allergique importante ou urticaire ;</li>
<li>lésions étendues ou très nombreuses ;</li>
<li>apparition de cloques ;</li>
<li>peau qui gonfle, devient très rouge, chaude ou douloureuse (signes possibles d'infection) ;</li>
<li>démangeaisons qui persistent ou gênent beaucoup, notamment le sommeil.</li>
</ul>
<p>En cas de gêne respiratoire, de gonflement du visage ou des lèvres, ou de malaise, appelez immédiatement le 15 ou le 112. Pour un bébé, une femme enceinte ou une personne fragile, demandez un avis médical sans attendre.</p>
<h2>Sommeil, stress, anxiété : un impact à ne pas négliger</h2>
<p>L'ARS Île-de-France souligne que les effets psychologiques constituent souvent l'impact sanitaire le plus important d'une infestation : troubles du sommeil, fatigue, anxiété, isolement. L'Anses note aussi que la peur d'être stigmatisé pousse certaines personnes à ne pas en parler, ce qui retarde le traitement. Avoir des punaises de lit n'est pas lié à un manque d'hygiène. Si le sommeil ou le moral sont durablement affectés, parlez-en à votre médecin.</p>
<h2>Et ensuite ?</h2>
<p>Si les piqûres s'accompagnent d'autres indices, agissez vite : ne déplacez pas vos affaires dans d'autres pièces, ne dormez pas ailleurs dans le logement et suivez notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a>. Pour la suite : <a href="/prix-traitement-punaises-de-lit-toulouse.html">les prix d'un traitement à Toulouse</a>, <a href="/combien-de-temps-se-debarrasser-punaises-de-lit.html">combien de temps pour s'en débarrasser</a> et, si vous êtes locataire, <a href="/punaises-de-lit-locataire-proprietaire.html">qui paie le traitement</a>. Le numéro national d'information est le 0806 706 806 (prix d'un appel local), et le site officiel stop-punaises.gouv.fr.</p>
<p class="note">Sources consultées le 19 octobre 2026 : ARS Île-de-France, « Punaises de lit en Île-de-France : prévention, piqûres et traitements » (mise à jour août 2026) ; Gouvernement du Québec, « Piqûres de punaises de lit » (juin 2023) ; Manuel MSD grand public, « Infestation de punaises de lit » (J. Dinulos, révision novembre 2025) ; Anses, « Bed bugs in 13 questions » (octobre 2023) ; ARS Auvergne-Rhône-Alpes, dépliant « Punaises de lit » (mai 2024). Ce guide ne remplace pas l'avis d'un professionnel de santé.</p>''',
faq=[("Comment reconnaître une piqûre de punaise de lit ?","Ce sont de petits boutons rouges qui démangent, proches de piqûres de moustique, souvent groupés ou alignés par trois à cinq sur les zones découvertes la nuit (bras, jambes, épaules, cou). Ils sont souvent découverts au réveil. Seuls, ils ne prouvent pas la présence de punaises : cherchez aussi des insectes, des points noirs ou des taches de sang sur la literie."),
("Combien de temps durent les piqûres de punaises de lit ?","En général quelques jours, environ une semaine, si la peau n'est pas piquée à nouveau. La réaction peut toutefois apparaître de quelques heures à 10 jours après la piqûre."),
("Les punaises de lit transmettent-elles des maladies ?","Non. L'Anses et les agences régionales de santé indiquent que les punaises de lit ne transmettent pas de maladie. Le risque vient surtout du grattage, qui peut provoquer une infection de la peau, et de l'impact sur le sommeil et le moral."),
("Que mettre sur une piqûre de punaise de lit ?","Lavez la peau à l'eau fraîche et au savon doux, évitez de gratter et demandez conseil à un pharmacien pour une crème apaisante. Si les démangeaisons sont fortes, un médecin peut prescrire un traitement adapté."),
("Quand faut-il consulter pour des piqûres de punaises de lit ?","En cas de réaction allergique, de lésions étendues, de cloques, de peau gonflée, chaude ou douloureuse, ou de démangeaisons qui empêchent de dormir. En cas de gêne respiratoire ou de gonflement du visage, appelez le 15 ou le 112.")],
date='2026-10-19')

guide('terre-de-diatomee-insecticides-remedes-punaises-de-lit.html',
"Terre de diatomée, insecticides, remèdes maison : ce qui marche contre les punaises de lit",
"Terre de diatomée, bombes insecticides, huiles essentielles, produits interdits : ce que disent l'Anses et les études sur l'efficacité et les risques des remèdes contre les punaises de lit.",
"Terre de diatomée, insecticides, remèdes maison : ce qui marche et ce qui ne marche pas",
"Diatomée, insecticides, remèdes maison",
'''<p class="intro">Face aux punaises de lit, le premier réflexe est souvent d'acheter une bombe insecticide, un sachet de terre de diatomée ou un spray « naturel ». Certains de ces produits ont un intérêt limité, d'autres ne servent à rien, et quelques-uns sont dangereux. Voici ce que disent l'Anses, les centres antipoison et les études scientifiques, pour éviter de perdre du temps et de l'argent, ou de mettre sa santé en jeu.</p>
<h2>La réponse courte</h2>
<ul>
<li><strong>Ce qui marche</strong> : les méthodes mécaniques et thermiques (aspiration, lavage à 60 °C, sèche-linge chaud, vapeur sèche, congélation), que l'Anses recommande en premier.</li>
<li><strong>Terre de diatomée</strong> : une efficacité reconnue par l'Anses, mais lente, partielle et seulement en complément. À utiliser uniquement sous forme de produit autorisé, en respectant le mode d'emploi, car la poussière irrite les voies respiratoires.</li>
<li><strong>Bombes et fumigènes</strong> : peu ou pas d'effet dans les études, car le produit n'atteint pas les cachettes et beaucoup de punaises sont résistantes.</li>
<li><strong>Huiles essentielles et remèdes « verts »</strong> : résultats faibles ou très variables selon les produits, aucun ne remplace un traitement complet.</li>
<li><strong>À ne jamais utiliser</strong> : les produits interdits achetés sur un marché, à l'étranger ou en ligne, comme le Sniper 1000 (dichlorvos), responsable d'intoxications graves et de décès en France.</li>
</ul>
<h2>Pourquoi les insecticides marchent de moins en moins</h2>
<p>L'Anses cite la <strong>résistance croissante des punaises aux insecticides</strong> parmi les causes de la hausse des infestations. Utiliser des produits chimiques sans méthode accentue encore cette résistance, réduit leur efficacité, pollue le logement et expose à des intoxications. L'agence recommande donc les méthodes non chimiques en premier, que l'on traite soi-même ou que l'on fasse appel à un professionnel. Le traitement chimique reste un dernier recours, confié à une entreprise dont les techniciens détiennent le certificat <strong>Certibiocide</strong>.</p>
<h2>Les bombes et fumigènes insecticides</h2>
<p>Les diffuseurs automatiques (« foggers ») vendus en magasin ont été testés par des chercheurs de l'université d'État de l'Ohio (S. C. Jones et J. L. Bryant, <em>Journal of Economic Entomology</em>, 2012) : trois marques du commerce, cinq populations de punaises de lit. Résultat : <strong>peu ou pas d'effet</strong> sur les insectes. Le brouillard se dépose sur les surfaces visibles, alors que les punaises passent l'essentiel de leur temps cachées dans les coutures, les fentes, sous le matelas ou au fond des moquettes. Plusieurs populations étaient en plus résistantes au produit.</p>
<p>Les auteurs concluent que ces produits ne devraient pas être recommandés : ils coûtent de l'argent, retardent un traitement efficace et peuvent renforcer la résistance.</p>
<h2>Les intoxications : un risque réel</h2>
<p>Les centres antipoison ont enregistré <strong>1 056 appels</strong> liés à l'usage d'insecticides contre les punaises de lit entre 2007 et 2021 (Anses, février 2023). Dans 76 % des cas, les personnes exposées ont eu des symptômes : irritation respiratoire ou ORL, irritation de la peau, maux de tête, douleurs abdominales, vertiges. Douze cas étaient graves, dont cinq chez des enfants, et un enfant est décédé. Dans 11 % des cas, le produit avait été utilisé à une dose supérieure à celle indiquée sur l'étiquette.</p>
<p>Si vous utilisez malgré tout un insecticide vendu en magasin, respectez strictement la dose, aérez, tenez les enfants et les animaux à l'écart et respectez le délai avant de réoccuper la pièce indiqué sur l'emballage. En cas de malaise, appelez un centre antipoison ou le 15.</p>
<h2>Sniper 1000 et produits interdits : danger</h2>
<p>Le <strong>Sniper 1000 EC DDVP</strong> contient du dichlorvos, une substance interdite en France depuis 2013. Il circule pourtant encore, vendu sur des marchés, dans des bazars ou rapporté de l'étranger. Dans un rapport d'octobre 2023, l'Anses a analysé les cas enregistrés par les centres antipoison entre janvier 2018 et juin 2023 : <strong>170 événements, 206 personnes exposées</strong>, un nombre en hausse constante, et trois décès. Ces expositions avaient lieu au domicile, surtout lors de la lutte contre les punaises de lit et les cafards. L'agence estime que le nombre réel de cas est sous-estimé.</p>
<p>Notre conseil est simple : <strong>n'achetez jamais d'insecticide hors des circuits de vente classiques</strong>, et ne gardez pas chez vous un produit sans étiquette en français. Si vous en avez un, ne l'utilisez pas et demandez à votre déchèterie comment vous en débarrasser.</p>
<h2>La terre de diatomée : utile, mais pas miracle</h2>
<p>La terre de diatomée est une poudre minérale faite de micro-algues fossilisées. Elle agit physiquement : elle abîme la couche protectrice de l'insecte, qui se dessèche. Les punaises ne peuvent donc pas y devenir résistantes comme aux insecticides chimiques.</p>
<ul>
<li><strong>Ce qu'en dit l'Anses</strong> : les insecticides à base de terre de diatomée (kieselguhr) ou de dioxyde de silicium ont « une bonne efficacité ». Mais à l'intérieur d'un logement, ils peuvent irriter les voies respiratoires. L'agence recommande de n'utiliser que des produits disposant d'une <strong>autorisation de mise sur le marché</strong> (numéro de la forme FR-20AA-XXXX sur l'emballage) et de respecter strictement leurs conditions d'emploi.</li>
<li><strong>C'est lent</strong> : la poudre peut mettre plusieurs jours à tuer une punaise, qui continue de piquer entre-temps.</li>
<li><strong>Les résultats varient selon le produit</strong> : dans une étude en double aveugle de l'université d'État du Mississippi (J. Goddard, <em>Insects</em>, 2014), une terre de diatomée pure n'a tué que 11 % des punaises ou moins, une poudre de diatomée additionnée d'insecticide 27 % au mieux, et un gel de silice jusqu'à environ 50 %, après six mois de vieillissement du dépôt. Les insecticides de synthèse de référence faisaient beaucoup mieux sur les punaises sensibles, mais aucun produit ne dépassait 50 % sur une souche résistante.</li>
<li><strong>Attention à la poussière</strong> : la terre de diatomée naturelle contient un peu de silice cristalline (0,1 à 4 %), et la terre calcinée beaucoup plus (20 à 60 %), selon l'INRS. Inhalée, la silice cristalline est classée cancérogène et peut provoquer une silicose. N'utilisez pas de terre de diatomée « pour piscine » ou de filtration, qui est souvent calcinée, et n'en répandez jamais de grandes quantités dans une chambre.</li>
</ul>
<p>Si vous en utilisez, déposez une <strong>fine couche</strong>, presque invisible, dans les fentes, derrière les plinthes et sous le sommier, là où les punaises passent, jamais sur le lit ni en tas. Elle ne fait que compléter l'aspiration, le lavage et la vapeur.</p>
<h2>Huiles essentielles et sprays « naturels »</h2>
<p>Des chercheurs de l'université Rutgers (N. Singh, C. Wang et R. Cooper, <em>Journal of Economic Entomology</em>, 2014) ont testé neuf produits du commerce à base d'huiles essentielles. Pulvérisés directement sur les punaises, la plupart n'en tuaient que <strong>0 à 30 %</strong> en dix jours. Deux produits faisaient beaucoup mieux au contact direct, mais restaient lents et peu efficaces quand les punaises pouvaient choisir où se poser (10 % de mortalité ou moins dans ce test). Aucun effet répulsif n'a été mesuré. Les auteurs demandent des essais en conditions réelles avant toute recommandation.</p>
<p>En pratique, une huile essentielle ne tue que les punaises qu'elle touche directement, comme la vapeur, et elle ne les fait pas fuir durablement. Les huiles essentielles peuvent en outre irriter la peau et les voies respiratoires et sont déconseillées sans avis médical pour les jeunes enfants, les femmes enceintes et les animaux.</p>
<h2>Vinaigre, alcool, bicarbonate, lavande</h2>
<p>Ces remèdes circulent beaucoup en ligne. Aucun des organismes consultés pour ce guide (Anses, stop-punaises.gouv.fr, agences régionales de santé) ne les recommande, et nous n'avons trouvé aucune étude sérieuse montrant qu'ils peuvent éliminer une infestation. Au mieux, ils tuent quelques insectes au contact ; au pire, ils font perdre des semaines pendant lesquelles les punaises se multiplient et se dispersent. L'alcool à brûler est en plus inflammable : ne le pulvérisez jamais sur une literie.</p>
<h2>Ce qui marche vraiment</h2>
<p>L'Anses recommande de combiner des méthodes mécaniques et thermiques, ciblées et proportionnées à l'infestation :</p>
<ol>
<li><strong>Désencombrer et aspirer</strong> soigneusement toutes les surfaces, coutures du matelas et plinthes comprises, puis fermer le sac et le jeter dans un sac poubelle fermé à l'extérieur.</li>
<li><strong>Laver le linge à plus de 55 °C</strong> (60 °C en pratique) ou le passer au sèche-linge chaud.</li>
<li><strong>Congeler</strong> ce qui ne se lave pas : au moins 72 heures à -18 °C ou moins, dans un sac fermé.</li>
<li><strong>Passer la vapeur sèche</strong> à 120 °C ou plus sur le matelas, le sommier, le canapé et les fentes. Notre guide <a href="/vapeur-seche-punaises-de-lit.html">vapeur sèche</a> explique la bonne technique.</li>
<li><strong>Faire appel à un professionnel</strong> si l'infestation persiste malgré ces gestes, plutôt que d'enchaîner les produits du commerce.</li>
</ol>
<p>Selon l'Anses, environ deux tiers des personnes infestées se débarrassent des punaises en moins de deux mois. Pour le calendrier détaillé, voir <a href="/combien-de-temps-se-debarrasser-punaises-de-lit.html">combien de temps pour s'en débarrasser</a> ; pour les premiers gestes, <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a> ; et pour le budget, <a href="/prix-traitement-punaises-de-lit-toulouse.html">les prix d'un traitement à Toulouse</a>.</p>
<p class="note">Sources consultées le 23 octobre 2026 : Anses, « Les punaises de lit en 13 questions » (octobre 2023) ; Anses, communiqué sur les intoxications liées aux insecticides contre les punaises de lit, repris par VIDAL (février 2023) ; Anses, rapport de toxicovigilance « Expositions au produit SNIPER 1000 EC DDVP » (octobre 2023) ; S. C. Jones et J. L. Bryant, « Ineffectiveness of Over-the-Counter Total-Release Foggers Against the Bed Bug », <em>Journal of Economic Entomology</em> (2012) ; J. Goddard, « Long-Term Efficacy of Various Natural or Green Insecticides against Bed Bugs: A Double-Blind Study », <em>Insects</em> (2014) ; N. Singh, C. Wang et R. Cooper, « Potential of Essential Oil-Based Pesticides and Detergents for Bed Bug Control », <em>Journal of Economic Entomology</em> (2014) ; INRS, « Silice cristalline ». Ce guide ne remplace pas l'avis d'un professionnel de la désinsectisation ou de santé.</p>''',
faq=[("La terre de diatomée tue-t-elle les punaises de lit ?","Oui, mais lentement et partiellement. L'Anses reconnaît une bonne efficacité aux produits autorisés à base de terre de diatomée, qui dessèchent l'insecte. Il faut souvent plusieurs jours, et les résultats varient beaucoup selon les produits. Elle ne s'utilise qu'en fine couche, en complément de l'aspiration, du lavage et de la vapeur."),
("La terre de diatomée est-elle dangereuse ?","Sa poussière irrite les voies respiratoires. L'Anses recommande de n'utiliser que des produits disposant d'une autorisation de mise sur le marché et de suivre leur mode d'emploi. Évitez la terre de diatomée calcinée, vendue notamment pour les piscines, qui peut contenir beaucoup de silice cristalline."),
("Les bombes insecticides sont-elles efficaces contre les punaises de lit ?","Non, en général. Une étude de l'université d'État de l'Ohio (2012) a montré que trois diffuseurs du commerce n'avaient que peu ou pas d'effet : le produit n'atteint pas les cachettes et beaucoup de punaises sont résistantes. Ces produits exposent en plus à des intoxications."),
("Les huiles essentielles font-elles fuir les punaises de lit ?","Non. Dans une étude de l'université Rutgers (2014), la plupart des produits à base d'huiles essentielles ne tuaient que 0 à 30 % des punaises pulvérisées directement, et aucun effet répulsif n'a été mesuré."),
("Le Sniper 1000 est-il autorisé en France ?","Non. Le Sniper 1000 contient du dichlorvos, interdit en France depuis 2013. L'Anses a recensé 206 personnes exposées et trois décès entre 2018 et mi-2023. N'utilisez jamais ce type de produit acheté sur un marché, à l'étranger ou en ligne.")],
date='2026-10-23')

# 13. COPROPRIETE (2026-10-26)
guide('punaises-de-lit-copropriete-syndic.html',
"Punaises de lit en copropriété : rôle du syndic, qui paie, que faire",
"Punaises de lit dans un immeuble en copropriété : quand prévenir le syndic, ce que disent la loi de 1965 et la loi de 1989, qui paie le traitement et comment organiser une lutte coordonnée.",
"Punaises de lit en copropriété : le rôle du syndic et qui paie",
"Copropriété et syndic",
'''<p class="intro">Dans un immeuble, les punaises de lit passent d'un appartement à l'autre par les gaines, les plinthes, les prises électriques ou les meubles déposés dans les parties communes. Traiter un seul logement quand le voisin est infesté ne règle souvent rien. Voici qui doit agir en copropriété, qui paie, et comment s'organiser pour éviter les réinfestations.</p>
<h2>La réponse courte</h2>
<ul>
<li><strong>Un seul logement touché</strong> : c'est une affaire privée. Le propriétaire occupant fait traiter son logement ; en location, c'est en principe le bailleur qui paie (loi du 6 juillet 1989).</li>
<li><strong>Plusieurs logements ou parties communes touchés</strong> : le syndic doit être prévenu. Il est chargé de la conservation et de l'entretien de l'immeuble et peut organiser un traitement coordonné.</li>
<li><strong>Le coût des parties communes</strong> est en principe supporté par l'ensemble des copropriétaires, selon les règles de répartition des charges. Celui des logements reste à la charge de leurs propriétaires.</li>
<li><strong>Un propriétaire qui ne fait rien</strong> alors que son lot contamine l'immeuble peut voir sa responsabilité engagée.</li>
</ul>
<h2>Ce que disent les textes</h2>
<ul>
<li><strong>Loi du 10 juillet 1965, article 14</strong> : le syndicat des copropriétaires a pour objet la conservation de l'immeuble et l'administration des parties communes. Il peut être tenu responsable des dommages qui ont leur origine dans les parties communes.</li>
<li><strong>Même loi, article 18</strong> : le syndic administre l'immeuble et pourvoit à sa conservation, à sa garde et à son entretien. En cas d'urgence, il peut faire réaliser de sa propre initiative les travaux nécessaires à la sauvegarde de l'immeuble, à charge d'en informer les copropriétaires et de convoquer une assemblée générale.</li>
<li><strong>Même loi, article 9</strong> : chaque copropriétaire use librement de son lot, à condition de ne pas porter atteinte aux droits des autres. Un foyer d'infestation laissé sans traitement peut être considéré comme un trouble pour les voisins.</li>
<li><strong>Loi du 6 juillet 1989, article 6</strong> (modifié par la loi ELAN de 2018) : le bailleur doit louer un logement décent, exempt de toute infestation d'espèces nuisibles et parasites.</li>
<li><strong>Code de la santé publique, article R. 1331-45</strong> (décret du 29 juillet 2023, en vigueur depuis le 1er octobre 2023) : toutes les mesures nécessaires doivent être prises pour prévenir la prolifération des « animaux causes de nuisances pour la santé humaine » dans les locaux d'habitation et, en cas d'urgence, pour y remédier par le nettoyage, la désinfection et la lutte contre les nuisibles.</li>
</ul>
<h2>Qui fait quoi dans l'immeuble</h2>
<h3>L'occupant (propriétaire ou locataire)</h3>
<p>Il prévient le plus tôt possible : le bailleur s'il est locataire, le syndic si les signes apparaissent aussi chez les voisins ou dans les parties communes. Il facilite l'accès de l'entreprise et suit les consignes de préparation. La réponse du ministère du Logement publiée au Journal officiel le 23 avril 2024 rappelle que le locataire ne peut pas s'opposer à l'intervention, et que la notice annexée aux baux précise qu'il doit permettre l'accès au logement pour la désinsectisation.</p>
<h3>Le bailleur</h3>
<p>Il fait traiter le logement loué et en supporte le coût, sauf s'il prouve que le locataire est responsable de l'infestation (voir notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire</a>). Il informe le syndic si l'infestation risque de toucher l'immeuble. La cour d'appel de Paris (30 juin 2022, n° 22/00511) a admis que le copropriétaire bailleur qui n'agit pas après une mise en demeure du syndicat peut devoir lui rembourser le coût des interventions.</p>
<h3>Le syndic</h3>
<p>Il centralise les signalements, informe les résidents sans désigner de logement, fait établir un diagnostic par une entreprise, demande des devis et coordonne les passages pour que tous les logements concernés soient traités dans la même période. Il fait traiter les parties communes touchées (locaux poubelles, caves, couloirs, gaines). Si un occupant refuse l'accès alors que l'immeuble est menacé, le syndicat peut saisir le juge.</p>
<h3>Le conseil syndical et l'assemblée générale</h3>
<p>Le conseil syndical assiste et contrôle le syndic. Il peut lui demander d'inscrire la question à l'ordre du jour de l'assemblée générale : traitement global, budget de prévention, règles sur les encombrants et les meubles déposés dans les parties communes.</p>
<h2>Pourquoi un traitement coordonné</h2>
<p>Les punaises de lit se déplacent entre logements mitoyens. Les pouvoirs publics, à la suite de l'avis de l'Anses de 2023, insistent sur l'importance d'agir tôt. Un traitement réalisé appartement par appartement, à plusieurs semaines d'écart, laisse aux insectes le temps de se réfugier chez le voisin et de revenir. En pratique, une bonne coordination consiste à :</p>
<ol>
<li>Faire inspecter les logements voisins de celui qui est infesté (dessus, dessous, de part et d'autre), par exemple avec une <a href="/detection-canine-punaises-de-lit-toulouse.html">détection canine</a>.</li>
<li>Traiter en même temps tous les logements où des punaises sont trouvées, avec la même entreprise si possible.</li>
<li>Prévoir les deux ou trois passages habituels et une surveillance pendant plusieurs semaines (voir <a href="/combien-de-temps-se-debarrasser-punaises-de-lit.html">combien de temps pour s'en débarrasser</a>).</li>
<li>Interdire le dépôt de matelas et de meubles dans les parties communes, et rappeler comment <a href="/faut-il-jeter-matelas-punaises-de-lit.html">jeter un matelas infesté</a> sans contaminer l'immeuble.</li>
</ol>
<h2>Modèle de démarche pour un copropriétaire ou un locataire</h2>
<ol>
<li>Rassemblez les preuves : photos des insectes ou des traces, date des premières piqûres, diagnostic écrit d'une entreprise si possible.</li>
<li>Écrivez au syndic (email puis lettre recommandée avec accusé de réception) en décrivant les faits et en demandant une inspection des logements voisins et des parties communes.</li>
<li>Si vous êtes locataire, écrivez en parallèle à votre bailleur ou à votre agence.</li>
<li>Sans réponse, sollicitez le conseil syndical, puis le service hygiène de votre mairie.</li>
<li>Pour connaître vos droits, l'ADIL de la Haute-Garonne informe gratuitement locataires et propriétaires. Le site public stop-punaises.gouv.fr et son numéro 0806 706 806 donnent aussi des conseils.</li>
</ol>
<p class="note">Sources consultées le 26 octobre 2026 : loi n° 65-557 du 10 juillet 1965 (articles 9, 14 et 18), telle que présentée par Me R. Hairon (avocat.fr), MesDépanneurs.fr (mars 2026) et MySweetImmo (novembre 2023) ; loi n° 89-462 du 6 juillet 1989, article 6 ; décret n° 2023-695 du 29 juillet 2023 et article R. 1331-45 du code de la santé publique, cités dans les réponses ministérielles aux questions écrites n° 12118 et 12399 (JO du 12 décembre 2023) ; réponse du ministère du Logement à la question écrite n° 12397 (JO du 23 avril 2024) ; Me V. Simonnet, « Punaises de lit : bailleur, locataire ou syndic, qui doit payer ? » (mis à jour en octobre 2024), pour l'arrêt de la cour d'appel de Paris du 30 juin 2022 ; Anses, avis et rapport de juillet 2023 ; INC, « Punaises de lit et logement collectif » (janvier 2025). Cette page donne une information générale et ne remplace pas un conseil juridique : votre règlement de copropriété et un professionnel du droit restent les références pour un cas précis.</p>''',
faq=[("Le syndic est-il obligé d'intervenir contre les punaises de lit ?","Le syndic doit pourvoir à la conservation, à la garde et à l'entretien de l'immeuble (article 18 de la loi du 10 juillet 1965). Si les parties communes sont touchées ou si l'infestation s'étend à plusieurs logements, il lui revient d'organiser un diagnostic et un traitement coordonné. Pour un seul logement, l'affaire reste en principe privée."),
("Qui paie le traitement des punaises de lit en copropriété ?","Le traitement des parties communes est en principe réparti entre tous les copropriétaires selon les règles de charges. Le traitement d'un logement est payé par son propriétaire, y compris quand il est loué, sauf faute prouvée du locataire."),
("Un voisin refuse de traiter son appartement, que faire ?","Prévenez le syndic par écrit. Il peut mettre en demeure le copropriétaire concerné et, si l'immeuble est menacé, le syndicat peut saisir le juge. Un copropriétaire qui laisse un foyer d'infestation se propager peut voir sa responsabilité engagée."),
("Faut-il prévenir ses voisins en cas de punaises de lit ?","C'est vivement conseillé. Les punaises passent facilement d'un logement à l'autre, et un voisin infesté qui ne se traite pas peut vous réinfester. Informer le syndic permet de prévenir les résidents sans désigner votre logement."),
("Le locataire peut-il refuser l'accès à l'entreprise de désinsectisation ?","Non. La notice d'information annexée aux baux précise que le locataire doit permettre l'accès au logement pour la désinsectisation, et sa responsabilité peut être engagée en cas de refus.")],
date='2026-10-26')

# 14. TOURNEFEUILLE (2026-10-29)
guide('punaises-de-lit-tournefeuille.html',
"Punaises de lit à Tournefeuille (31170) : que faire, qui contacter",
"Punaises de lit à Tournefeuille : premiers gestes en maison ou en appartement, contacts utiles (mairie, CCAS, ADIL 31), encombrants et déchèterie, prix d'un traitement et devis gratuit.",
"Punaises de lit à Tournefeuille : que faire et qui contacter",
"Tournefeuille",
'''<p class="intro">Tournefeuille, commune de Toulouse Métropole limitrophe de Toulouse à l'ouest, compte 30 168 habitants selon l'Insee (population de référence 2023). Comme partout dans la métropole, les punaises de lit y arrivent surtout dans les bagages, les meubles d'occasion et lors des déménagements. Voici les bons réflexes et les contacts locaux si vous en trouvez chez vous.</p>
<h2>Un parc de logements surtout fait de maisons</h2>
<p>D'après les données Insee 2023, les maisons représentent environ 57,5 % des logements de Tournefeuille et les appartements 42,5 %. Environ 56 % des résidences principales sont occupées par leur propriétaire et 44 % par des locataires. Ce profil change la façon d'aborder une infestation :</p>
<ul>
<li><strong>En maison</strong>, la surface à inspecter est plus grande et les punaises peuvent se cacher dans plusieurs chambres, le canapé du salon ou une chambre d'amis peu utilisée. Une inspection pièce par pièce, voire une <a href="/detection-canine-punaises-de-lit-toulouse.html">détection canine</a>, aide à cibler le traitement et à ne pas payer pour des pièces saines.</li>
<li><strong>En appartement</strong>, les logements voisins peuvent être touchés. Si vous êtes en copropriété, lisez notre guide sur <a href="/punaises-de-lit-copropriete-syndic.html">le rôle du syndic</a>.</li>
<li><strong>En location</strong>, le bailleur doit fournir un logement exempt de toute infestation d'espèces nuisibles et parasites (article 6 de la loi du 6 juillet 1989). Le détail figure dans notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire : qui paie ?</a></li>
</ul>
<h2>Les premiers gestes, dès les premiers signes</h2>
<ol>
<li><strong>Confirmez</strong> : cherchez des insectes bruns de la taille d'un pépin de pomme, des petites taches noires sur les coutures du matelas et du sommier, des mues. Notre guide <a href="/reconnaitre-punaises-de-lit.html">reconnaître les punaises de lit</a> vous aide à faire le tri. Des piqûres seules ne suffisent pas à conclure (voir <a href="/piqures-punaises-de-lit.html">piqûres de punaises de lit</a>).</li>
<li><strong>Ne déplacez rien</strong> d'une pièce à l'autre et ne dormez pas ailleurs dans la maison : vous risquez d'étendre l'infestation.</li>
<li><strong>Lavez le linge à 60 °C</strong> ou passez-le au sèche-linge chaud au moins 30 minutes, puis rangez-le dans des sacs fermés, comme le recommande le site officiel stop-punaises.gouv.fr.</li>
<li><strong>N'utilisez pas d'insecticide en spray ou en diffuseur</strong> : ils dispersent les punaises sans les éliminer (voir <a href="/terre-de-diatomee-insecticides-remedes-punaises-de-lit.html">ce qui marche et ce qui ne marche pas</a>).</li>
<li><strong>Faites établir un diagnostic</strong> par une entreprise certifiée, puis comparez les devis. Notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a> détaille la préparation.</li>
</ol>
<h2>Se débarrasser d'un matelas ou d'un meuble infesté à Tournefeuille</h2>
<p>Ne déposez jamais un matelas infesté sur le trottoir sans rendez-vous : il peut être récupéré et contaminer un autre foyer. Emballez-le dans un film plastique fermé et rendez-le inutilisable (voir <a href="/faut-il-jeter-matelas-punaises-de-lit.html">faut-il jeter son matelas ?</a>). Ensuite, à Tournefeuille :</p>
<ul>
<li><strong>Encombrants</strong> : la collecte se fait uniquement sur rendez-vous auprès de Toulouse Métropole Interventions, au 0800 201 440 (appel gratuit) ou en ligne sur le site de Toulouse Métropole. Les objets sont sortis la veille au soir, au plus tôt à 20 h, et chaque objet doit peser 50 kg maximum. Le guide pratique de la ville indique qu'on peut aussi s'inscrire auprès du secrétariat des services techniques municipaux.</li>
<li><strong>Déchèterie</strong> : le guide pratique de la ville oriente vers la déchèterie Decoset de Plaisance-du-Touch, 2 rue du Docteur Charcot (05 62 89 03 41). Depuis le 1er mars 2024, le Pass déchèterie est obligatoire pour y accéder (demande sur decoset.fr). La déchèterie de Cugnaux, 1 route de Portet, figure aussi dans la liste des déchèteries de la métropole.</li>
</ul>
<h2>Les contacts utiles à Tournefeuille et autour</h2>
<ul>
<li><strong>Mairie de Tournefeuille</strong> : place de la Mairie, 31170 Tournefeuille, 05 62 13 21 21, du lundi au vendredi de 8 h 30 à 17 h 30.</li>
<li><strong>CCAS et service Logement de la ville</strong> : allée Samuel Paty, derrière l'hôtel de ville, 05 62 13 21 09 (service Logement sur rendez-vous). Le CCAS accueille aussi un Point Conseil Budget, utile si le coût d'un traitement met votre budget en difficulté.</li>
<li><strong>ADIL de la Haute-Garonne</strong> : 4 rue Furgole, 31000 Toulouse, 05 61 22 46 22. Information juridique gratuite pour les locataires et les propriétaires, par exemple en cas de désaccord sur la prise en charge du traitement.</li>
<li><strong>Information nationale</strong> : 0806 706 806 (prix d'un appel local) et <a href="https://stop-punaises.gouv.fr/" rel="noopener">stop-punaises.gouv.fr</a>.</li>
<li><strong>Votre médecin ou votre pharmacien</strong> si les piqûres provoquent une forte réaction ou une gêne importante.</li>
</ul>
<h2>Combien coûte un traitement à Tournefeuille ?</h2>
<p>Aucune source publique ne donne de tarif propre à Tournefeuille : les fourchettes observées pour la métropole toulousaine servent de repère, et certaines entreprises ajoutent des frais de déplacement. Le prix dépend surtout de la surface, du nombre de pièces touchées, du degré d'infestation et de la méthode (chaleur, vapeur, cryogénie, produits biocides, souvent combinés). Pour une maison, demandez si le devis porte sur toute la surface ou seulement sur les pièces infestées, et combien de passages sont inclus. Nos fourchettes de prix, sourcées et mises à jour, sont dans le guide <a href="/prix-traitement-punaises-de-lit-toulouse.html">prix d'un traitement contre les punaises de lit à Toulouse</a>.</p>
<h2>Bien choisir l'entreprise</h2>
<ul>
<li>Exigez le <strong>certificat Certibiocide</strong> si l'entreprise utilise des produits biocides.</li>
<li>Demandez un <strong>diagnostic avant devis</strong> et un devis écrit détaillé : méthode, nombre de passages, délai entre les passages, garantie éventuelle.</li>
<li>Méfiez-vous des prix annoncés au téléphone sans visite et des demandes de paiement intégral avant intervention.</li>
</ul>
<p class="note">Sources consultées le 29 octobre 2026 : Insee, populations de référence 2023 et recensement 2023 (statut d'occupation et type de logement, données reprises par villesavivre.fr) ; Toulouse Métropole, pages « Commune de Tournefeuille », « Les encombrants » et « Les déchèteries » ; Ville de Tournefeuille, guide pratique 2026 ; ARS Occitanie, fiche pratique punaises de lit (2021) ; stop-punaises.gouv.fr ; loi n° 89-462 du 6 juillet 1989, article 6. Tada House est un service de mise en relation, sans lien avec la mairie de Tournefeuille ni avec Toulouse Métropole.</p>''',
faq=[("Qui contacter à Tournefeuille en cas de punaises de lit ?","Pour le traitement, une entreprise de désinsectisation certifiée. Pour vos droits de locataire ou de propriétaire, l'ADIL de la Haute-Garonne (05 61 22 46 22) informe gratuitement. La mairie (05 62 13 21 21) et son CCAS (05 62 13 21 09) peuvent vous orienter, notamment en cas de difficulté de logement ou de budget."),
("Comment jeter un matelas infesté à Tournefeuille ?","Emballez-le dans un film plastique fermé et rendez-le inutilisable, puis prenez rendez-vous pour la collecte des encombrants auprès de Toulouse Métropole Interventions au 0800 201 440, ou apportez-le en déchèterie avec votre Pass déchèterie. Ne le laissez jamais sur le trottoir sans rendez-vous."),
("Faut-il traiter toute la maison ?","Pas forcément. Un diagnostic, visuel ou par détection canine, permet de savoir quelles pièces sont touchées. Les pièces voisines de la zone infestée sont souvent incluses par précaution. Demandez que le devis précise les pièces traitées et le nombre de passages."),
("Le prix est-il différent à Tournefeuille et à Toulouse ?","Aucune source publique ne donne de tarif propre à Tournefeuille. Les fourchettes de prix de la métropole toulousaine servent de repère ; certaines entreprises facturent en plus un déplacement. Faites préciser ce point sur le devis.")],
date='2026-10-29')

# 15. CASTANET-TOLOSAN (2026-11-02)
guide('punaises-de-lit-castanet-tolosan.html',
"Punaises de lit à Castanet-Tolosan (31320) : que faire, qui contacter",
"Punaises de lit à Castanet-Tolosan : premiers gestes en appartement, contacts utiles (mairie, France Services, ADIL 31), encombrants et déchèteries du Sicoval, prix d'un traitement et devis gratuit.",
"Punaises de lit à Castanet-Tolosan : que faire et qui contacter",
"Castanet-Tolosan",
'''<p class="intro">Castanet-Tolosan, au sud-est de Toulouse, compte 15 317 habitants selon l'Insee (population municipale 2023). La commune ne fait pas partie de Toulouse Métropole : elle appartient à la communauté d'agglomération du Sicoval, ce qui change les démarches pour les encombrants et la déchèterie. Voici les bons réflexes et les contacts locaux si vous trouvez des punaises de lit chez vous.</p>
<h2>Une commune surtout d'appartements et de locataires</h2>
<p>D'après les données Insee 2023, les appartements représentent environ 63,7 % des logements de Castanet-Tolosan et les maisons 36,3 %. Environ 55 % des résidences principales sont occupées par des locataires et 45 % par leur propriétaire. Ce profil compte quand une infestation apparaît :</p>
<ul>
<li><strong>En appartement</strong>, les punaises peuvent passer d'un logement à l'autre par les gaines, les plinthes ou les parties communes. Prévenez vos voisins et, en copropriété, le syndic : notre guide sur <a href="/punaises-de-lit-copropriete-syndic.html">le rôle du syndic</a> explique qui fait quoi.</li>
<li><strong>En location</strong>, le bailleur doit fournir un logement exempt de toute infestation d'espèces nuisibles et parasites (article 6 de la loi du 6 juillet 1989). Prévenez-le par écrit dès les premiers signes. Le détail figure dans notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire : qui paie ?</a></li>
<li><strong>En maison</strong>, la surface à inspecter est plus grande : une <a href="/detection-canine-punaises-de-lit-toulouse.html">détection canine</a> aide à cibler les pièces réellement touchées.</li>
</ul>
<h2>Les premiers gestes, dès les premiers signes</h2>
<ol>
<li><strong>Confirmez</strong> : cherchez des insectes bruns de la taille d'un pépin de pomme, des petites taches noires sur les coutures du matelas et du sommier, des mues. Notre guide <a href="/reconnaitre-punaises-de-lit.html">reconnaître les punaises de lit</a> vous aide à faire le tri. Des piqûres seules ne suffisent pas à conclure (voir <a href="/piqures-punaises-de-lit.html">piqûres de punaises de lit</a>).</li>
<li><strong>Ne déplacez rien</strong> d'une pièce à l'autre et n'allez pas dormir sur le canapé : vous risquez d'étendre l'infestation.</li>
<li><strong>Lavez le linge à 60 °C</strong> ou passez-le au sèche-linge chaud au moins 30 minutes, puis rangez-le dans des sacs fermés, comme le recommande le site officiel stop-punaises.gouv.fr.</li>
<li><strong>N'utilisez pas d'insecticide en spray ou en diffuseur</strong> : ils dispersent les punaises sans les éliminer (voir <a href="/terre-de-diatomee-insecticides-remedes-punaises-de-lit.html">ce qui marche et ce qui ne marche pas</a>).</li>
<li><strong>Faites établir un diagnostic</strong> par une entreprise certifiée, puis comparez les devis. Notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a> détaille la préparation.</li>
</ol>
<h2>Se débarrasser d'un matelas ou d'un meuble infesté à Castanet-Tolosan</h2>
<p>Ne déposez jamais un matelas infesté sur le trottoir ou près des colonnes de tri : il peut être récupéré et contaminer un autre foyer. Emballez-le dans un film plastique fermé et rendez-le inutilisable (voir <a href="/faut-il-jeter-matelas-punaises-de-lit.html">faut-il jeter son matelas ?</a>). À Castanet-Tolosan, c'est le Sicoval qui gère les déchets, pas Toulouse Métropole :</p>
<ul>
<li><strong>Déchèterie</strong> : la solution la plus adaptée pour un matelas infesté. La plus proche est celle de Ramonville, chemin des Romains (05 34 65 41 78), fermée le lundi et les jours fériés ; le Sicoval gère aussi les déchèteries de Montgiscard et de Labège. Depuis le 1er mars 2024, le Pass Déchèterie est obligatoire pour y accéder ; il est gratuit et se demande en ligne sur le site du Sicoval.</li>
<li><strong>Collecte des encombrants</strong> : le Sicoval propose un enlèvement à domicile sur rendez-vous (05 62 24 02 02 ou démarches en ligne sur sicoval.fr), mais ce service vise les objets en bon état, à raison de 5 objets au maximum par collecte. Un matelas infesté et emballé relève plutôt de la déchèterie : en cas de doute, posez la question au Sicoval en précisant la présence de punaises.</li>
</ul>
<h2>Les contacts utiles à Castanet-Tolosan et autour</h2>
<ul>
<li><strong>Mairie de Castanet-Tolosan</strong> : 29 avenue de Toulouse, 31320 Castanet-Tolosan, 05 62 71 70 40.</li>
<li><strong>France Services de Castanet-Tolosan</strong> : à la même adresse, sur rendez-vous au 05 34 66 73 10. Utile pour être accompagné dans une démarche administrative, par exemple auprès de la CAF.</li>
<li><strong>Sicoval, relation usagers</strong> : 05 62 24 02 02 pour les déchets, le Pass Déchèterie et les encombrants.</li>
<li><strong>ADIL de la Haute-Garonne</strong> : 4 rue Furgole, 31000 Toulouse, 05 61 22 46 22. Information juridique gratuite pour les locataires et les propriétaires, par exemple en cas de désaccord sur la prise en charge du traitement.</li>
<li><strong>Information nationale</strong> : 0806 706 806 (prix d'un appel local) et <a href="https://stop-punaises.gouv.fr/" rel="noopener">stop-punaises.gouv.fr</a>.</li>
<li><strong>Votre médecin ou votre pharmacien</strong> si les piqûres provoquent une forte réaction ou une gêne importante.</li>
</ul>
<h2>Combien coûte un traitement à Castanet-Tolosan ?</h2>
<p>Aucune source publique ne donne de tarif propre à Castanet-Tolosan : les fourchettes observées pour l'agglomération toulousaine servent de repère, et certaines entreprises ajoutent des frais de déplacement. Le prix dépend surtout de la surface, du nombre de pièces touchées, du degré d'infestation et de la méthode (chaleur, vapeur, cryogénie, produits biocides, souvent combinés). En appartement, demandez si l'entreprise peut traiter en même temps les logements voisins touchés, ce qui limite le risque de réinfestation. Nos fourchettes de prix, sourcées et mises à jour, sont dans le guide <a href="/prix-traitement-punaises-de-lit-toulouse.html">prix d'un traitement contre les punaises de lit à Toulouse</a>.</p>
<h2>Bien choisir l'entreprise</h2>
<ul>
<li>Exigez le <strong>certificat Certibiocide</strong> si l'entreprise utilise des produits biocides.</li>
<li>Demandez un <strong>diagnostic avant devis</strong> et un devis écrit détaillé : méthode, nombre de passages, délai entre les passages, garantie éventuelle.</li>
<li>Méfiez-vous des prix annoncés au téléphone sans visite et des demandes de paiement intégral avant intervention.</li>
</ul>
<p class="note">Sources consultées le 2 novembre 2026 : Insee, population municipale 2023 et recensement 2023 (type de logement et statut d'occupation, données reprises par villesavivre.fr) ; base Banatic du ministère de l'Intérieur (rattachement de la commune à la CA du Sicoval) ; Sicoval, calendrier de collecte 2025 (encombrants sur rendez-vous, déchèteries, Pass Déchèterie) ; Ville de Castanet-Tolosan, magazine Castanet Lien ; CAF de la Haute-Garonne, page France Services Castanet-Tolosan ; stop-punaises.gouv.fr ; loi n° 89-462 du 6 juillet 1989, article 6. Tada House est un service de mise en relation, sans lien avec la mairie de Castanet-Tolosan ni avec le Sicoval.</p>''',
faq=[("Qui contacter à Castanet-Tolosan en cas de punaises de lit ?","Pour le traitement, une entreprise de désinsectisation certifiée. Pour vos droits de locataire ou de propriétaire, l'ADIL de la Haute-Garonne (05 61 22 46 22) informe gratuitement. La mairie (05 62 71 70 40) et France Services (05 34 66 73 10) peuvent vous orienter dans vos démarches."),
("Comment jeter un matelas infesté à Castanet-Tolosan ?","Emballez-le dans un film plastique fermé et rendez-le inutilisable, puis apportez-le dans une déchèterie du Sicoval, par exemple celle de Ramonville, avec votre Pass Déchèterie. La collecte des encombrants du Sicoval vise les objets en bon état : renseignez-vous au 05 62 24 02 02. Ne laissez jamais le matelas sur le trottoir."),
("Les règles de Toulouse Métropole s'appliquent-elles à Castanet-Tolosan ?","Non pour les déchets : Castanet-Tolosan dépend du Sicoval, qui gère ses propres déchèteries et sa collecte d'encombrants. Les règles sur les punaises de lit (obligations du bailleur, rôle du syndic) sont en revanche les mêmes partout en France."),
("Le prix est-il différent à Castanet-Tolosan et à Toulouse ?","Aucune source publique ne donne de tarif propre à Castanet-Tolosan. Les fourchettes de prix de l'agglomération toulousaine servent de repère ; certaines entreprises facturent en plus un déplacement. Faites préciser ce point sur le devis.")],
date='2026-11-02')

# 16. RAMONVILLE-SAINT-AGNE (2026-11-05)
guide('punaises-de-lit-ramonville-saint-agne.html',
"Punaises de lit à Ramonville-Saint-Agne (31520) : que faire, qui contacter",
"Punaises de lit à Ramonville-Saint-Agne : premiers gestes en appartement ou en résidence étudiante, déchèterie du Sicoval, contacts utiles (mairie, Crous, ADIL 31), prix et devis gratuit.",
"Punaises de lit à Ramonville-Saint-Agne : que faire et qui contacter",
"Ramonville-Saint-Agne",
'''<p class="intro">Ramonville-Saint-Agne, au sud-est de Toulouse, compte 15 158 habitants selon l'Insee (population municipale en vigueur). Comme Castanet-Tolosan, la commune ne fait pas partie de Toulouse Métropole : elle appartient à la communauté d'agglomération du Sicoval. Proche des campus du sud-est toulousain, elle accueille aussi des étudiants, avec notamment une résidence du Crous. Voici les bons réflexes et les contacts locaux si vous trouvez des punaises de lit chez vous.</p>
<h2>Une commune d'appartements, de locataires et d'étudiants</h2>
<p>D'après les données Insee 2023, les appartements représentent environ 68 % des logements de Ramonville-Saint-Agne et les maisons 32 %. Environ 51,5 % des résidences principales sont occupées par des locataires et 48,5 % par leur propriétaire. Les 15 à 24 ans représentent 15,7 % de la population. Ce profil compte quand une infestation apparaît :</p>
<ul>
<li><strong>En appartement</strong>, les punaises peuvent passer d'un logement à l'autre par les gaines, les plinthes ou les parties communes. Prévenez vos voisins et, en copropriété, le syndic : notre guide sur <a href="/punaises-de-lit-copropriete-syndic.html">le rôle du syndic</a> explique qui fait quoi.</li>
<li><strong>En location</strong>, le bailleur doit fournir un logement exempt de toute infestation d'espèces nuisibles et parasites (article 6 de la loi du 6 juillet 1989). Prévenez-le par écrit dès les premiers signes. Le détail figure dans notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire : qui paie ?</a></li>
<li><strong>En résidence étudiante ou en colocation</strong>, signalez le problème tout de suite au gestionnaire de la résidence ou au propriétaire, par écrit, sans attendre que l'infestation s'étende aux chambres voisines. Le Crous gère notamment la résidence Jean Auriol, 6 mail Françoise Dolto à Ramonville. Notre guide <a href="/punaises-de-lit-etudiants-toulouse.html">punaises de lit et étudiants à Toulouse</a> détaille les démarches et qui paie.</li>
</ul>
<h2>Les premiers gestes, dès les premiers signes</h2>
<ol>
<li><strong>Confirmez</strong> : cherchez des insectes bruns de la taille d'un pépin de pomme, des petites taches noires sur les coutures du matelas et du sommier, des mues. Notre guide <a href="/reconnaitre-punaises-de-lit.html">reconnaître les punaises de lit</a> vous aide à faire le tri. Des piqûres seules ne suffisent pas à conclure (voir <a href="/piqures-punaises-de-lit.html">piqûres de punaises de lit</a>).</li>
<li><strong>Ne déplacez rien</strong> d'une pièce à l'autre, n'allez pas dormir chez un ami ou sur le canapé sans précaution : vous risquez d'étendre l'infestation.</li>
<li><strong>Lavez le linge à 60 °C</strong> ou passez-le au sèche-linge chaud au moins 30 minutes, puis rangez-le dans des sacs fermés, comme le recommande le site officiel stop-punaises.gouv.fr.</li>
<li><strong>N'utilisez pas d'insecticide en spray ou en diffuseur</strong> : ils dispersent les punaises sans les éliminer (voir <a href="/terre-de-diatomee-insecticides-remedes-punaises-de-lit.html">ce qui marche et ce qui ne marche pas</a>).</li>
<li><strong>Faites établir un diagnostic</strong> par une entreprise certifiée, puis comparez les devis. Notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a> détaille la préparation.</li>
</ol>
<h2>Se débarrasser d'un matelas ou d'un meuble infesté à Ramonville</h2>
<p>Ne déposez jamais un matelas infesté sur le trottoir ou près des conteneurs : il peut être récupéré et contaminer un autre foyer. Emballez-le dans un film plastique fermé et rendez-le inutilisable (voir <a href="/faut-il-jeter-matelas-punaises-de-lit.html">faut-il jeter son matelas ?</a>). À Ramonville, c'est le Sicoval qui gère les déchets, pas Toulouse Métropole :</p>
<ul>
<li><strong>Déchèterie</strong> : la commune a sa propre déchèterie du Sicoval, chemin des Romains (05 34 65 41 78), fermée le lundi et les jours fériés. Depuis le 1er mars 2024, le Pass Déchèterie est obligatoire pour accéder aux déchèteries du Sicoval ; il est gratuit et se demande en ligne sur le site du Sicoval.</li>
<li><strong>Collecte des encombrants</strong> : le Sicoval propose un enlèvement à domicile sur rendez-vous (05 62 24 02 02), mais ce service vise les objets en bon état. Un matelas infesté et emballé relève plutôt de la déchèterie : en cas de doute, posez la question au Sicoval en précisant la présence de punaises.</li>
</ul>
<h2>Les contacts utiles à Ramonville-Saint-Agne et autour</h2>
<ul>
<li><strong>Mairie de Ramonville-Saint-Agne</strong> : place Charles-de-Gaulle, 31520 Ramonville-Saint-Agne, 05 61 75 21 21.</li>
<li><strong>Crous Toulouse Occitanie</strong> : pour un logement en résidence universitaire, passez d'abord par l'accueil ou le gestionnaire de votre résidence (résidence Jean Auriol : 05 62 25 62 62).</li>
<li><strong>Sicoval, relation usagers</strong> : 05 62 24 02 02 pour les déchets, le Pass Déchèterie et les encombrants.</li>
<li><strong>ADIL de la Haute-Garonne</strong> : 4 rue Furgole, 31000 Toulouse, 05 61 22 46 22. Information juridique gratuite pour les locataires et les propriétaires, par exemple en cas de désaccord sur la prise en charge du traitement.</li>
<li><strong>Information nationale</strong> : 0806 706 806 (prix d'un appel local) et <a href="https://stop-punaises.gouv.fr/" rel="noopener">stop-punaises.gouv.fr</a>.</li>
<li><strong>Votre médecin ou votre pharmacien</strong> si les piqûres provoquent une forte réaction ou une gêne importante.</li>
</ul>
<h2>Combien coûte un traitement à Ramonville-Saint-Agne ?</h2>
<p>Aucune source publique ne donne de tarif propre à Ramonville-Saint-Agne : les fourchettes observées pour l'agglomération toulousaine servent de repère, et certaines entreprises ajoutent des frais de déplacement. Le prix dépend surtout de la surface, du nombre de pièces touchées, du degré d'infestation et de la méthode (chaleur, vapeur, cryogénie, produits biocides, souvent combinés). Pour un studio ou une chambre, le coût est en général bien inférieur à celui d'une maison entière. Nos fourchettes de prix, sourcées et mises à jour, sont dans le guide <a href="/prix-traitement-punaises-de-lit-toulouse.html">prix d'un traitement contre les punaises de lit à Toulouse</a>.</p>
<h2>Bien choisir l'entreprise</h2>
<ul>
<li>Exigez le <strong>certificat Certibiocide</strong> si l'entreprise utilise des produits biocides.</li>
<li>Demandez un <strong>diagnostic avant devis</strong> et un devis écrit détaillé : méthode, nombre de passages, délai entre les passages, garantie éventuelle.</li>
<li>Méfiez-vous des prix annoncés au téléphone sans visite et des demandes de paiement intégral avant intervention.</li>
</ul>
<p class="note">Sources consultées le 5 novembre 2026 : Insee, population municipale et recensement 2023 (type de logement, statut d'occupation, structure par âge, données reprises par villesavivre.fr) ; base Banatic du ministère de l'Intérieur (rattachement de la commune à la CA du Sicoval, population municipale, coordonnées de la mairie) ; Sicoval, calendrier de collecte 2025 (déchèterie de Ramonville, encombrants sur rendez-vous, Pass Déchèterie) ; location-etudiant.fr (résidence Crous Jean Auriol) ; stop-punaises.gouv.fr ; loi n° 89-462 du 6 juillet 1989, article 6. Tada House est un service de mise en relation, sans lien avec la mairie de Ramonville-Saint-Agne, le Sicoval ni le Crous.</p>''',
faq=[("Qui contacter à Ramonville-Saint-Agne en cas de punaises de lit ?","Pour le traitement, une entreprise de désinsectisation certifiée. Pour vos droits de locataire ou de propriétaire, l'ADIL de la Haute-Garonne (05 61 22 46 22) informe gratuitement. La mairie (05 61 75 21 21) peut vous orienter dans vos démarches. En résidence étudiante, prévenez d'abord le gestionnaire de la résidence."),
("Comment jeter un matelas infesté à Ramonville-Saint-Agne ?","Emballez-le dans un film plastique fermé et rendez-le inutilisable, puis apportez-le à la déchèterie du Sicoval de Ramonville, chemin des Romains, avec votre Pass Déchèterie gratuit. Ne le laissez jamais sur le trottoir."),
("Étudiant à Ramonville, qui paie le traitement ?","En location classique, le bailleur doit fournir un logement sans nuisibles, sauf s'il prouve que l'infestation vient du locataire. En résidence Crous, signalez le problème par écrit au gestionnaire, qui organise l'intervention. Notre guide étudiants détaille les cas de colocation et de résidence."),
("Le prix est-il différent à Ramonville-Saint-Agne et à Toulouse ?","Aucune source publique ne donne de tarif propre à Ramonville-Saint-Agne. Les fourchettes de prix de l'agglomération toulousaine servent de repère ; certaines entreprises facturent en plus un déplacement. Faites préciser ce point sur le devis.")],
date='2026-11-05')

# 17. BALMA (2026-11-09)
guide('punaises-de-lit-balma.html',
"Punaises de lit à Balma (31130) : que faire, qui contacter",
"Punaises de lit à Balma : premiers gestes en maison ou en appartement, encombrants et déchèterie de Toulouse Métropole, contacts utiles (mairie, ADIL 31), prix et devis gratuit.",
"Punaises de lit à Balma : que faire et qui contacter",
"Balma",
'''<p class="intro">Balma, commune de Toulouse Métropole limitrophe de Toulouse à l'est, compte 17 772 habitants selon l'Insee (population municipale en vigueur). Les punaises de lit y arrivent comme ailleurs dans la métropole : dans les bagages, les meubles et matelas d'occasion, lors d'un déménagement ou depuis un logement voisin. Voici les bons réflexes et les contacts locaux si vous en trouvez chez vous.</p>
<h2>Un parc partagé entre maisons et appartements</h2>
<p>D'après les données Insee 2023, les appartements représentent environ 54,8 % des logements de Balma et les maisons 45,2 %. Environ 55,9 % des résidences principales sont occupées par leur propriétaire et 44,1 % par des locataires. Les deux situations sont donc fréquentes, et la bonne démarche n'est pas la même :</p>
<ul>
<li><strong>En maison</strong>, la surface à inspecter est plus grande : chambres, canapé, chambre d'amis peu utilisée. Une inspection pièce par pièce, voire une <a href="/detection-canine-punaises-de-lit-toulouse.html">détection canine</a>, aide à cibler le traitement et à ne pas payer pour des pièces saines.</li>
<li><strong>En appartement</strong>, les punaises peuvent passer d'un logement à l'autre par les gaines, les plinthes ou les parties communes. Prévenez vos voisins et, en copropriété, le syndic : notre guide sur <a href="/punaises-de-lit-copropriete-syndic.html">le rôle du syndic</a> explique qui fait quoi.</li>
<li><strong>En location</strong>, le bailleur doit fournir un logement exempt de toute infestation d'espèces nuisibles et parasites (article 6 de la loi du 6 juillet 1989). Prévenez-le par écrit dès les premiers signes. Le détail figure dans notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire : qui paie ?</a></li>
</ul>
<h2>Les premiers gestes, dès les premiers signes</h2>
<ol>
<li><strong>Confirmez</strong> : cherchez des insectes bruns de la taille d'un pépin de pomme, des petites taches noires sur les coutures du matelas et du sommier, des mues. Notre guide <a href="/reconnaitre-punaises-de-lit.html">reconnaître les punaises de lit</a> vous aide à faire le tri. Des piqûres seules ne suffisent pas à conclure (voir <a href="/piqures-punaises-de-lit.html">piqûres de punaises de lit</a>).</li>
<li><strong>Ne déplacez rien</strong> d'une pièce à l'autre et n'allez pas dormir ailleurs sans précaution : vous risquez d'étendre l'infestation.</li>
<li><strong>Lavez le linge à 60 °C</strong> ou passez-le au sèche-linge chaud au moins 30 minutes, puis rangez-le dans des sacs fermés, comme le recommande le site officiel stop-punaises.gouv.fr.</li>
<li><strong>N'utilisez pas d'insecticide en spray ou en diffuseur</strong> : ils dispersent les punaises sans les éliminer (voir <a href="/terre-de-diatomee-insecticides-remedes-punaises-de-lit.html">ce qui marche et ce qui ne marche pas</a>).</li>
<li><strong>Faites établir un diagnostic</strong> par une entreprise certifiée, puis comparez les devis. Notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a> détaille la préparation.</li>
</ol>
<h2>Se débarrasser d'un matelas ou d'un meuble infesté à Balma</h2>
<p>Ne déposez jamais un matelas infesté sur le trottoir sans rendez-vous ni près des conteneurs : il peut être récupéré et contaminer un autre foyer, et le dépôt sauvage est passible d'une amende pouvant aller jusqu'à 1 500 € selon Toulouse Métropole. Emballez-le dans un film plastique fermé et rendez-le inutilisable (voir <a href="/faut-il-jeter-matelas-punaises-de-lit.html">faut-il jeter son matelas ?</a>). À Balma, les déchets relèvent de Toulouse Métropole :</p>
<ul>
<li><strong>Déchèterie</strong> : il n'y a pas de déchèterie sur la commune. La plus proche dans la liste de Toulouse Métropole est celle de L'Union, rue d'Ariane. Les déchèteries sont gérées par Decoset et le Pass déchèterie, gratuit, est obligatoire depuis le 1er mars 2024 (demande sur decoset.fr). Toulouse Métropole recommande l'apport en déchèterie, les délais de collecte des encombrants étant longs.</li>
<li><strong>Collecte des encombrants</strong> : uniquement sur rendez-vous, en ligne sur le site de Toulouse Métropole ou au 0800 201 440 (appel gratuit depuis un poste fixe) pour les communes de la métropole hors Toulouse. Les objets sont sortis au plus tôt la veille à 20 h, avec le numéro de demande visible, et seuls les objets déclarés sont enlevés. Le matelas ne figure pas explicitement dans la liste publiée : précisez-le lors de la prise de rendez-vous et signalez qu'il est emballé.</li>
</ul>
<h2>Les contacts utiles à Balma et autour</h2>
<ul>
<li><strong>Mairie de Balma</strong> : 8 allée de l'Appel du 18 Juin 1940, 31130 Balma, 05 61 24 92 92.</li>
<li><strong>Toulouse Métropole, déchets</strong> : 0800 201 440 pour les questions de collecte, d'encombrants et de déchèteries.</li>
<li><strong>ADIL de la Haute-Garonne</strong> : 4 rue Furgole, 31000 Toulouse, 05 61 22 46 22. Information juridique gratuite pour les locataires et les propriétaires, par exemple en cas de désaccord sur la prise en charge du traitement.</li>
<li><strong>Information nationale</strong> : 0806 706 806 (prix d'un appel local) et <a href="https://stop-punaises.gouv.fr/" rel="noopener">stop-punaises.gouv.fr</a>.</li>
<li><strong>Votre médecin ou votre pharmacien</strong> si les piqûres provoquent une forte réaction ou une gêne importante.</li>
</ul>
<h2>Combien coûte un traitement à Balma ?</h2>
<p>Aucune source publique ne donne de tarif propre à Balma : les fourchettes observées pour l'agglomération toulousaine servent de repère, et certaines entreprises ajoutent des frais de déplacement. Le prix dépend surtout de la surface, du nombre de pièces touchées, du degré d'infestation et de la méthode (chaleur, vapeur, cryogénie, produits biocides, souvent combinés). Une maison entière coûte en général bien plus cher qu'une chambre ou un studio. Nos fourchettes de prix, sourcées et mises à jour, sont dans le guide <a href="/prix-traitement-punaises-de-lit-toulouse.html">prix d'un traitement contre les punaises de lit à Toulouse</a>.</p>
<h2>Bien choisir l'entreprise</h2>
<ul>
<li>Exigez le <strong>certificat Certibiocide</strong> si l'entreprise utilise des produits biocides.</li>
<li>Demandez un <strong>diagnostic avant devis</strong> et un devis écrit détaillé : méthode, nombre de passages, délai entre les passages, garantie éventuelle.</li>
<li>Méfiez-vous des prix annoncés au téléphone sans visite et des demandes de paiement intégral avant intervention.</li>
</ul>
<p class="note">Sources consultées le 9 novembre 2026 : Insee, population municipale et recensement 2023 (type de logement, statut d'occupation, données reprises par villesavivre.fr) ; base Banatic du ministère de l'Intérieur (rattachement de la commune à Toulouse Métropole, population municipale, coordonnées de la mairie) ; Toulouse Métropole, pages commune de Balma, encombrants (mise à jour du 14 octobre 2026) et déchèteries ; stop-punaises.gouv.fr ; loi n° 89-462 du 6 juillet 1989, article 6. Tada House est un service de mise en relation, sans lien avec la mairie de Balma ni Toulouse Métropole.</p>''',
faq=[("Qui contacter à Balma en cas de punaises de lit ?","Pour le traitement, une entreprise de désinsectisation certifiée. Pour vos droits de locataire ou de propriétaire, l'ADIL de la Haute-Garonne (05 61 22 46 22) informe gratuitement. La mairie de Balma (05 61 24 92 92) peut vous orienter dans vos démarches."),
("Comment jeter un matelas infesté à Balma ?","Emballez-le dans un film plastique fermé et rendez-le inutilisable, puis apportez-le en déchèterie, par exemple à L'Union, avec votre Pass déchèterie gratuit. Vous pouvez aussi prendre rendez-vous pour la collecte des encombrants au 0800 201 440 en précisant qu'il s'agit d'un matelas emballé. Ne le laissez jamais sur le trottoir sans rendez-vous."),
("Le prix est-il différent à Balma et à Toulouse ?","Aucune source publique ne donne de tarif propre à Balma. Les fourchettes de prix de l'agglomération toulousaine servent de repère ; certaines entreprises facturent en plus un déplacement. Faites préciser ce point sur le devis.")],
date='2026-11-09')

# 18. COLOMIERS (2026-11-12)
guide('punaises-de-lit-colomiers.html',
"Punaises de lit à Colomiers (31770) : que faire, qui contacter",
"Punaises de lit à Colomiers : premiers gestes pour les locataires et les propriétaires, encombrants et déchèteries de Toulouse Métropole, contacts utiles (mairie, ADIL 31), prix et devis gratuit.",
"Punaises de lit à Colomiers : que faire et qui contacter",
"Colomiers",
'''<p class="intro">Colomiers, deuxième commune de Toulouse Métropole par la population, compte 40 882 habitants selon l'Insee (population municipale en vigueur). Les punaises de lit y arrivent comme ailleurs dans l'agglomération : dans les bagages, les meubles et matelas d'occasion, lors d'un déménagement ou depuis un logement voisin. Voici les bons réflexes et les contacts locaux si vous en trouvez chez vous.</p>
<h2>Une commune où les locataires sont majoritaires</h2>
<p>D'après les données Insee 2023, environ 51,5 % des résidences principales de Colomiers sont occupées par des locataires et 48,5 % par leur propriétaire. Les appartements représentent environ 58,2 % des logements et les maisons 41,8 %. La situation la plus fréquente est donc celle d'un locataire en appartement, et la démarche dépend de votre cas :</p>
<ul>
<li><strong>En location</strong>, le bailleur doit fournir un logement exempt de toute infestation d'espèces nuisibles et parasites (article 6 de la loi du 6 juillet 1989). Prévenez-le par écrit dès les premiers signes, en gardant une copie et des photos. Le détail figure dans notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire : qui paie ?</a> Si vous êtes logé par un bailleur social, signalez-le aussi à votre gardien ou à votre agence.</li>
<li><strong>En appartement</strong>, les punaises peuvent passer d'un logement à l'autre par les gaines, les plinthes ou les parties communes. Prévenez vos voisins et, en copropriété, le syndic : notre guide sur <a href="/punaises-de-lit-copropriete-syndic.html">le rôle du syndic</a> explique qui fait quoi.</li>
<li><strong>En maison</strong>, la surface à inspecter est plus grande : chambres, canapé, chambre d'amis peu utilisée. Une inspection pièce par pièce, voire une <a href="/detection-canine-punaises-de-lit-toulouse.html">détection canine</a>, aide à cibler le traitement et à ne pas payer pour des pièces saines.</li>
</ul>
<h2>Les premiers gestes, dès les premiers signes</h2>
<ol>
<li><strong>Confirmez</strong> : cherchez des insectes bruns de la taille d'un pépin de pomme, des petites taches noires sur les coutures du matelas et du sommier, des mues. Notre guide <a href="/reconnaitre-punaises-de-lit.html">reconnaître les punaises de lit</a> vous aide à faire le tri. Des piqûres seules ne suffisent pas à conclure (voir <a href="/piqures-punaises-de-lit.html">piqûres de punaises de lit</a>).</li>
<li><strong>Ne déplacez rien</strong> d'une pièce à l'autre et n'allez pas dormir ailleurs sans précaution : vous risquez d'étendre l'infestation.</li>
<li><strong>Lavez le linge à 60 °C</strong> ou passez-le au sèche-linge chaud au moins 30 minutes, puis rangez-le dans des sacs fermés, comme le recommande le site officiel stop-punaises.gouv.fr.</li>
<li><strong>N'utilisez pas d'insecticide en spray ou en diffuseur</strong> : ils dispersent les punaises sans les éliminer (voir <a href="/terre-de-diatomee-insecticides-remedes-punaises-de-lit.html">ce qui marche et ce qui ne marche pas</a>).</li>
<li><strong>Faites établir un diagnostic</strong> par une entreprise certifiée, puis comparez les devis. Notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a> détaille la préparation.</li>
</ol>
<h2>Se débarrasser d'un matelas ou d'un meuble infesté à Colomiers</h2>
<p>Ne déposez jamais un matelas infesté sur le trottoir sans rendez-vous ni près des bacs : il peut être récupéré et contaminer un autre foyer. Emballez-le dans un film plastique fermé et rendez-le inutilisable (voir <a href="/faut-il-jeter-matelas-punaises-de-lit.html">faut-il jeter son matelas ?</a>). À Colomiers, les déchets relèvent de Toulouse Métropole :</p>
<ul>
<li><strong>Déchèterie</strong> : la liste des déchèteries grand public publiée par Toulouse Métropole ne compte pas de déchèterie à Colomiers. Les plus proches sont celles de Cornebarrieu (chemin Saint-James) et de Plaisance-du-Touch (2 rue du Docteur Charcot). Elles sont gérées par Decoset et le Pass déchèterie, gratuit, est obligatoire depuis le 1er mars 2024 (demande sur decoset.fr). Toulouse Métropole recommande l'apport en déchèterie.</li>
<li><strong>Collecte des encombrants</strong> : uniquement sur rendez-vous, en ligne sur le site de Toulouse Métropole ou au 0800 201 440 (appel gratuit) pour les communes de la métropole hors Toulouse. Le service est réservé aux particuliers, pour des objets de 50 kg au plus. Les objets sont sortis au plus tôt la veille à 20 h sur le trottoir, avec le numéro de demande visible, jamais dans les aires de présentation des bacs. Le matelas ne figure pas explicitement dans la liste publiée : précisez-le lors de la prise de rendez-vous et signalez qu'il est emballé.</li>
</ul>
<h2>Les contacts utiles à Colomiers et autour</h2>
<ul>
<li><strong>Mairie de Colomiers</strong> : 1 place Alex Raymond, 31770 Colomiers, 05 61 15 22 22.</li>
<li><strong>Toulouse Métropole, déchets</strong> : 0800 201 440 pour les encombrants et les questions de collecte.</li>
<li><strong>ADIL de la Haute-Garonne</strong> : 4 rue Furgole, 31000 Toulouse, 05 61 22 46 22. Information juridique gratuite pour les locataires et les propriétaires, par exemple en cas de désaccord sur la prise en charge du traitement.</li>
<li><strong>Information nationale</strong> : 0806 706 806 (prix d'un appel local) et <a href="https://stop-punaises.gouv.fr/" rel="noopener">stop-punaises.gouv.fr</a>.</li>
<li><strong>Votre médecin ou votre pharmacien</strong> si les piqûres provoquent une forte réaction ou une gêne importante.</li>
</ul>
<h2>Combien coûte un traitement à Colomiers ?</h2>
<p>Aucune source publique ne donne de tarif propre à Colomiers : les fourchettes observées pour l'agglomération toulousaine servent de repère, et certaines entreprises ajoutent des frais de déplacement. Le prix dépend surtout de la surface, du nombre de pièces touchées, du degré d'infestation et de la méthode (chaleur, vapeur, cryogénie, produits biocides, souvent combinés). Nos fourchettes de prix, sourcées et mises à jour, sont dans le guide <a href="/prix-traitement-punaises-de-lit-toulouse.html">prix d'un traitement contre les punaises de lit à Toulouse</a>.</p>
<h2>Bien choisir l'entreprise</h2>
<ul>
<li>Exigez le <strong>certificat Certibiocide</strong> si l'entreprise utilise des produits biocides.</li>
<li>Demandez un <strong>diagnostic avant devis</strong> et un devis écrit détaillé : méthode, nombre de passages, délai entre les passages, garantie éventuelle.</li>
<li>Méfiez-vous des prix annoncés au téléphone sans visite et des demandes de paiement intégral avant intervention.</li>
</ul>
<p class="note">Sources consultées le 12 novembre 2026 : Insee, recensement 2023 (type de logement, statut d'occupation, données reprises par villesavivre.fr) ; base Banatic du ministère de l'Intérieur (rattachement à Toulouse Métropole, population municipale, coordonnées de la mairie) ; Toulouse Métropole, pages déchèteries et encombrants ; Decoset, page déchèteries ; stop-punaises.gouv.fr ; loi n° 89-462 du 6 juillet 1989, article 6. Tada House est un service de mise en relation, sans lien avec la mairie de Colomiers ni Toulouse Métropole.</p>''',
faq=[("Qui contacter à Colomiers en cas de punaises de lit ?","Pour le traitement, une entreprise de désinsectisation certifiée. Pour vos droits de locataire ou de propriétaire, l'ADIL de la Haute-Garonne (05 61 22 46 22) informe gratuitement. La mairie de Colomiers (05 61 15 22 22) peut vous orienter dans vos démarches."),
("Comment jeter un matelas infesté à Colomiers ?","Emballez-le dans un film plastique fermé et rendez-le inutilisable, puis apportez-le en déchèterie, par exemple à Cornebarrieu ou à Plaisance-du-Touch, avec votre Pass déchèterie gratuit. Vous pouvez aussi prendre rendez-vous pour la collecte des encombrants au 0800 201 440 en précisant qu'il s'agit d'un matelas emballé. Ne le laissez jamais sur le trottoir sans rendez-vous."),
("Je suis locataire à Colomiers : qui paie le traitement ?","Le bailleur doit fournir un logement exempt de nuisibles (loi du 6 juillet 1989, article 6). Prévenez-le par écrit dès les premiers signes. La prise en charge dépend ensuite de l'origine de l'infestation et du moment où elle apparaît ; l'ADIL 31 peut vous conseiller gratuitement.")],
date='2026-11-12')

# 19. CUGNAUX (2026-11-16)
guide('punaises-de-lit-cugnaux.html',
"Punaises de lit à Cugnaux (31270) : que faire, qui contacter",
"Punaises de lit à Cugnaux : premiers gestes en maison ou en appartement, déchèterie de Cugnaux et encombrants de Toulouse Métropole, contacts utiles (mairie, ADIL 31), prix et devis gratuit.",
"Punaises de lit à Cugnaux : que faire et qui contacter",
"Cugnaux",
'''<p class="intro">Cugnaux, commune de Toulouse Métropole au sud-ouest de Toulouse, compte 20 662 habitants selon l'Insee (population municipale en vigueur), un chiffre en hausse d'environ 15 % entre 2017 et 2023. Une commune qui accueille beaucoup de nouveaux habitants voit aussi beaucoup de déménagements et de meubles d'occasion, deux voies classiques d'arrivée des punaises de lit. Voici les bons réflexes et les contacts locaux si vous en trouvez chez vous.</p>
<h2>Autant de maisons que d'appartements</h2>
<p>D'après les données Insee 2023, les maisons représentent environ 52,5 % des logements de Cugnaux et les appartements 47,5 %. Environ 51,9 % des résidences principales sont occupées par leur propriétaire et 48,1 % par des locataires. La démarche dépend donc beaucoup de votre situation :</p>
<ul>
<li><strong>En maison</strong>, la surface à inspecter est plus grande : chambres, canapé, chambre d'amis peu utilisée. Une inspection pièce par pièce, voire une <a href="/detection-canine-punaises-de-lit-toulouse.html">détection canine</a>, aide à cibler le traitement et à ne pas payer pour des pièces saines.</li>
<li><strong>En appartement</strong>, les punaises peuvent passer d'un logement à l'autre par les gaines, les plinthes ou les parties communes. Prévenez vos voisins et, en copropriété, le syndic : notre guide sur <a href="/punaises-de-lit-copropriete-syndic.html">le rôle du syndic</a> explique qui fait quoi.</li>
<li><strong>En location</strong>, le bailleur doit fournir un logement exempt de toute infestation d'espèces nuisibles et parasites (article 6 de la loi du 6 juillet 1989). Prévenez-le par écrit dès les premiers signes, en gardant une copie et des photos. Le détail figure dans notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire : qui paie ?</a></li>
<li><strong>Après un emménagement récent</strong>, inspectez les meubles, matelas et cartons dès leur arrivée, surtout s'ils viennent d'occasion ou d'un garde-meubles.</li>
</ul>
<h2>Les premiers gestes, dès les premiers signes</h2>
<ol>
<li><strong>Confirmez</strong> : cherchez des insectes bruns de la taille d'un pépin de pomme, des petites taches noires sur les coutures du matelas et du sommier, des mues. Notre guide <a href="/reconnaitre-punaises-de-lit.html">reconnaître les punaises de lit</a> vous aide à faire le tri. Des piqûres seules ne suffisent pas à conclure (voir <a href="/piqures-punaises-de-lit.html">piqûres de punaises de lit</a>).</li>
<li><strong>Ne déplacez rien</strong> d'une pièce à l'autre et n'allez pas dormir ailleurs sans précaution : vous risquez d'étendre l'infestation.</li>
<li><strong>Lavez le linge à 60 °C</strong> ou passez-le au sèche-linge chaud au moins 30 minutes, puis rangez-le dans des sacs fermés, comme le recommande le site officiel stop-punaises.gouv.fr.</li>
<li><strong>N'utilisez pas d'insecticide en spray ou en diffuseur</strong> : ils dispersent les punaises sans les éliminer (voir <a href="/terre-de-diatomee-insecticides-remedes-punaises-de-lit.html">ce qui marche et ce qui ne marche pas</a>).</li>
<li><strong>Faites établir un diagnostic</strong> par une entreprise certifiée, puis comparez les devis. Notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a> détaille la préparation.</li>
</ol>
<h2>Se débarrasser d'un matelas ou d'un meuble infesté à Cugnaux</h2>
<p>Ne déposez jamais un matelas infesté sur le trottoir sans rendez-vous ni près des bacs : il peut être récupéré et contaminer un autre foyer. Emballez-le dans un film plastique fermé et rendez-le inutilisable (voir <a href="/faut-il-jeter-matelas-punaises-de-lit.html">faut-il jeter son matelas ?</a>). À Cugnaux, les déchets relèvent de Toulouse Métropole :</p>
<ul>
<li><strong>Déchèterie de Cugnaux</strong> : contrairement à plusieurs communes voisines, Cugnaux a sa propre déchèterie grand public, 1 route de Portet. Elle est réservée aux particuliers et accepte notamment le mobilier et le tout-venant, dans la limite de 3 m³ par jour et par usager. Le Pass déchèterie, gratuit, est obligatoire depuis le 1er mars 2024 (demande sur decoset.fr), et les horaires sont publiés sur le site de Decoset.</li>
<li><strong>Collecte des encombrants</strong> : uniquement sur rendez-vous, en ligne sur le site de Toulouse Métropole ou au 0800 201 440 (appel gratuit) pour les communes de la métropole hors Toulouse. Les objets sont sortis au plus tôt la veille à 20 h, avec le numéro de demande visible. Le matelas ne figure pas explicitement dans la liste publiée : précisez-le lors de la prise de rendez-vous et signalez qu'il est emballé.</li>
</ul>
<h2>Les contacts utiles à Cugnaux et autour</h2>
<ul>
<li><strong>Mairie de Cugnaux</strong> : 5 place de l'Église, 31270 Cugnaux, 05 62 20 76 20.</li>
<li><strong>Toulouse Métropole, déchets</strong> : 0800 201 440 pour les encombrants et les questions de collecte.</li>
<li><strong>ADIL de la Haute-Garonne</strong> : 4 rue Furgole, 31000 Toulouse, 05 61 22 46 22. Information juridique gratuite pour les locataires et les propriétaires, par exemple en cas de désaccord sur la prise en charge du traitement.</li>
<li><strong>Information nationale</strong> : 0806 706 806 (prix d'un appel local) et <a href="https://stop-punaises.gouv.fr/" rel="noopener">stop-punaises.gouv.fr</a>.</li>
<li><strong>Votre médecin ou votre pharmacien</strong> si les piqûres provoquent une forte réaction ou une gêne importante.</li>
</ul>
<h2>Combien coûte un traitement à Cugnaux ?</h2>
<p>Aucune source publique ne donne de tarif propre à Cugnaux : les fourchettes observées pour l'agglomération toulousaine servent de repère, et certaines entreprises ajoutent des frais de déplacement. Le prix dépend surtout de la surface, du nombre de pièces touchées, du degré d'infestation et de la méthode (chaleur, vapeur, cryogénie, produits biocides, souvent combinés). Une maison entière coûte en général bien plus cher qu'une chambre ou un studio. Nos fourchettes de prix, sourcées et mises à jour, sont dans le guide <a href="/prix-traitement-punaises-de-lit-toulouse.html">prix d'un traitement contre les punaises de lit à Toulouse</a>.</p>
<h2>Bien choisir l'entreprise</h2>
<ul>
<li>Exigez le <strong>certificat Certibiocide</strong> si l'entreprise utilise des produits biocides.</li>
<li>Demandez un <strong>diagnostic avant devis</strong> et un devis écrit détaillé : méthode, nombre de passages, délai entre les passages, garantie éventuelle.</li>
<li>Méfiez-vous des prix annoncés au téléphone sans visite et des demandes de paiement intégral avant intervention.</li>
</ul>
<p class="note">Sources consultées le 16 novembre 2026 : Insee, recensement 2023 (type de logement, statut d'occupation, évolution de la population, données reprises par villesavivre.fr) ; base Banatic du ministère de l'Intérieur (rattachement à Toulouse Métropole, population municipale, coordonnées de la mairie) ; Toulouse Métropole, fiche de la déchèterie de Cugnaux, pages déchèteries et encombrants ; stop-punaises.gouv.fr ; loi n° 89-462 du 6 juillet 1989, article 6. Tada House est un service de mise en relation, sans lien avec la mairie de Cugnaux ni Toulouse Métropole.</p>''',
faq=[("Qui contacter à Cugnaux en cas de punaises de lit ?","Pour le traitement, une entreprise de désinsectisation certifiée. Pour vos droits de locataire ou de propriétaire, l'ADIL de la Haute-Garonne (05 61 22 46 22) informe gratuitement. La mairie de Cugnaux (05 62 20 76 20) peut vous orienter dans vos démarches."),
("Comment jeter un matelas infesté à Cugnaux ?","Emballez-le dans un film plastique fermé et rendez-le inutilisable, puis apportez-le à la déchèterie de Cugnaux, 1 route de Portet, avec votre Pass déchèterie gratuit. Vous pouvez aussi prendre rendez-vous pour la collecte des encombrants au 0800 201 440 en précisant qu'il s'agit d'un matelas emballé. Ne le laissez jamais sur le trottoir sans rendez-vous."),
("Le prix est-il différent à Cugnaux et à Toulouse ?","Aucune source publique ne donne de tarif propre à Cugnaux. Les fourchettes de prix de l'agglomération toulousaine servent de repère ; certaines entreprises facturent en plus un déplacement. Faites préciser ce point sur le devis.")],
date='2026-11-16')

# 20. L'UNION (2026-11-19)
guide('punaises-de-lit-l-union.html',
"Punaises de lit à L'Union (31240) : que faire, qui contacter",
"Punaises de lit à L'Union : premiers gestes dans une maison, aide aux proches âgés, déchèterie de L'Union et encombrants de Toulouse Métropole, contacts utiles (mairie, ADIL 31), prix et devis gratuit.",
"Punaises de lit à L'Union : que faire et qui contacter",
"L'Union",
'''<p class="intro">L'Union, commune de Toulouse Métropole au nord-est de Toulouse, compte 12 638 habitants selon l'Insee (population municipale en vigueur). Les punaises de lit y arrivent comme ailleurs dans l'agglomération : dans les bagages, les meubles et matelas d'occasion, lors d'un déménagement ou au retour d'un séjour. Voici les bons réflexes et les contacts locaux si vous en trouvez chez vous.</p>
<h2>Une commune de maisons, souvent occupées par leur propriétaire</h2>
<p>D'après les données Insee 2023, les maisons représentent environ 73,7 % des logements de L'Union et les appartements 26,3 %. Environ 70,8 % des résidences principales sont occupées par leur propriétaire et 29,2 % par des locataires. La population y est assez âgée : l'âge médian est de 51 ans et près de 31 % des habitants ont 65 ans ou plus. Cela change la manière de s'organiser :</p>
<ul>
<li><strong>En maison</strong>, la surface à inspecter est plus grande : chambres, canapé, chambre d'amis peu utilisée, pièce où l'on range les affaires des enfants ou petits-enfants de passage. Une inspection pièce par pièce, voire une <a href="/detection-canine-punaises-de-lit-toulouse.html">détection canine</a>, aide à cibler le traitement et à ne pas payer pour des pièces saines.</li>
<li><strong>Propriétaire occupant</strong>, c'est vous qui choisissez l'entreprise et payez le traitement : prenez le temps de comparer deux ou trois devis après diagnostic, sans céder à l'urgence.</li>
<li><strong>Pour un proche âgé</strong>, la préparation est souvent le plus difficile : laver tout le linge à 60 °C, vider les placards, déplacer les meubles du bord des murs, refaire un second passage deux à trois semaines plus tard. Prévoyez de l'aide de la famille ou des voisins et demandez à l'entreprise ce qu'elle prend en charge elle-même.</li>
<li><strong>En location</strong>, le bailleur doit fournir un logement exempt de toute infestation d'espèces nuisibles et parasites (article 6 de la loi du 6 juillet 1989). Prévenez-le par écrit dès les premiers signes. Le détail figure dans notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire : qui paie ?</a></li>
</ul>
<h2>Les premiers gestes, dès les premiers signes</h2>
<ol>
<li><strong>Confirmez</strong> : cherchez des insectes bruns de la taille d'un pépin de pomme, des petites taches noires sur les coutures du matelas et du sommier, des mues. Notre guide <a href="/reconnaitre-punaises-de-lit.html">reconnaître les punaises de lit</a> vous aide à faire le tri. Des piqûres seules ne suffisent pas à conclure (voir <a href="/piqures-punaises-de-lit.html">piqûres de punaises de lit</a>).</li>
<li><strong>Ne déplacez rien</strong> d'une pièce à l'autre et n'allez pas dormir ailleurs sans précaution : vous risquez d'étendre l'infestation, y compris chez les proches qui vous hébergent.</li>
<li><strong>Lavez le linge à 60 °C</strong> ou passez-le au sèche-linge chaud au moins 30 minutes, puis rangez-le dans des sacs fermés, comme le recommande le site officiel stop-punaises.gouv.fr.</li>
<li><strong>N'utilisez pas d'insecticide en spray ou en diffuseur</strong> : ils dispersent les punaises sans les éliminer et peuvent être dangereux pour la santé (voir <a href="/terre-de-diatomee-insecticides-remedes-punaises-de-lit.html">ce qui marche et ce qui ne marche pas</a>).</li>
<li><strong>Faites établir un diagnostic</strong> par une entreprise certifiée, puis comparez les devis. Notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a> détaille la préparation.</li>
</ol>
<h2>Se débarrasser d'un matelas ou d'un meuble infesté à L'Union</h2>
<p>Ne déposez jamais un matelas infesté sur le trottoir sans rendez-vous ni près des bacs : il peut être récupéré et contaminer un autre foyer. Emballez-le dans un film plastique fermé et rendez-le inutilisable (voir <a href="/faut-il-jeter-matelas-punaises-de-lit.html">faut-il jeter son matelas ?</a>). À L'Union, les déchets relèvent de Toulouse Métropole :</p>
<ul>
<li><strong>Déchèterie de L'Union</strong> : la commune a sa propre déchèterie, rue d'Ariane (quartier de Montredon), gérée par Decoset. Le Pass déchèterie, gratuit, est obligatoire depuis le 1er mars 2024 (demande sur decoset.fr). Vérifiez les horaires à jour sur le site de Decoset avant de vous déplacer.</li>
<li><strong>Collecte des encombrants</strong> : uniquement sur rendez-vous, en ligne sur le site de Toulouse Métropole ou au 0800 201 440 (appel gratuit) pour les communes de la métropole hors Toulouse. Les objets sont sortis au plus tôt la veille à 20 h, avec le numéro de demande visible, et seuls les objets déclarés sont enlevés. Le matelas ne figure pas explicitement dans la liste publiée : précisez-le lors de la prise de rendez-vous et signalez qu'il est emballé. C'est une solution utile si vous ne pouvez pas transporter un matelas vous-même.</li>
</ul>
<h2>Les contacts utiles à L'Union et autour</h2>
<ul>
<li><strong>Mairie de L'Union</strong> : 6 bis avenue des Pyrénées, 31240 L'Union, 05 62 89 22 89.</li>
<li><strong>Toulouse Métropole, déchets</strong> : 0800 201 440 pour les encombrants et les questions de collecte.</li>
<li><strong>ADIL de la Haute-Garonne</strong> : 4 rue Furgole, 31000 Toulouse, 05 61 22 46 22. Information juridique gratuite pour les locataires et les propriétaires, par exemple en cas de désaccord sur la prise en charge du traitement.</li>
<li><strong>Information nationale</strong> : 0806 706 806 (prix d'un appel local) et <a href="https://stop-punaises.gouv.fr/" rel="noopener">stop-punaises.gouv.fr</a>.</li>
<li><strong>Votre médecin ou votre pharmacien</strong> si les piqûres provoquent une forte réaction ou une gêne importante.</li>
</ul>
<h2>Combien coûte un traitement à L'Union ?</h2>
<p>Aucune source publique ne donne de tarif propre à L'Union : les fourchettes observées pour l'agglomération toulousaine servent de repère, et certaines entreprises ajoutent des frais de déplacement. Le prix dépend surtout de la surface, du nombre de pièces touchées, du degré d'infestation et de la méthode (chaleur, vapeur, cryogénie, produits biocides, souvent combinés). Une maison entière coûte en général bien plus cher qu'une chambre : d'où l'intérêt d'un diagnostic qui localise les foyers. Nos fourchettes de prix, sourcées et mises à jour, sont dans le guide <a href="/prix-traitement-punaises-de-lit-toulouse.html">prix d'un traitement contre les punaises de lit à Toulouse</a>.</p>
<h2>Bien choisir l'entreprise</h2>
<ul>
<li>Exigez le <strong>certificat Certibiocide</strong> si l'entreprise utilise des produits biocides.</li>
<li>Demandez un <strong>diagnostic avant devis</strong> et un devis écrit détaillé : méthode, nombre de passages, délai entre les passages, garantie éventuelle.</li>
<li>Méfiez-vous des démarchages à domicile ou par téléphone, des prix annoncés sans visite et des demandes de paiement intégral avant intervention. Si un proche âgé a signé un devis sous la pression, l'ADIL ou une association de consommateurs peut vous orienter.</li>
</ul>
<p class="note">Sources consultées le 19 novembre 2026 : Insee, recensement 2023 (type de logement, statut d'occupation, structure par âge, données reprises par villesavivre.fr) ; base Banatic du ministère de l'Intérieur (rattachement à Toulouse Métropole, population municipale, coordonnées de la mairie) ; Decoset, jeu de données « géolocalisation des équipements » (Haute-Garonne Open Data : déchèterie de L'Union, rue d'Ariane) ; Toulouse Métropole, pages déchèteries et encombrants ; stop-punaises.gouv.fr ; loi n° 89-462 du 6 juillet 1989, article 6. Tada House est un service de mise en relation, sans lien avec la mairie de L'Union ni Toulouse Métropole.</p>''',
faq=[("Qui contacter à L'Union en cas de punaises de lit ?","Pour le traitement, une entreprise de désinsectisation certifiée. Pour vos droits de locataire ou de propriétaire, l'ADIL de la Haute-Garonne (05 61 22 46 22) informe gratuitement. La mairie de L'Union (05 62 89 22 89) peut vous orienter dans vos démarches."),
("Comment jeter un matelas infesté à L'Union ?","Emballez-le dans un film plastique fermé et rendez-le inutilisable, puis apportez-le à la déchèterie de L'Union, rue d'Ariane, avec votre Pass déchèterie gratuit. Si vous ne pouvez pas le transporter, prenez rendez-vous pour la collecte des encombrants au 0800 201 440 en précisant qu'il s'agit d'un matelas emballé. Ne le laissez jamais sur le trottoir sans rendez-vous."),
("Mon parent âgé a des punaises de lit : comment l'aider ?","Aidez-le à confirmer l'infestation, à obtenir un diagnostic et à comparer les devis. Organisez la préparation (lavage du linge à 60 °C, sacs fermés, meubles écartés des murs) et le second passage. Évitez qu'il dorme ailleurs sans précaution, pour ne pas déplacer les punaises.")],
date='2026-11-19')

# 21. BLAGNAC (2026-11-26)
guide('punaises-de-lit-blagnac.html',
"Punaises de lit à Blagnac (31700) : que faire, qui contacter",
"Punaises de lit à Blagnac : premiers gestes en appartement, retour de voyage, droits des locataires, déchèterie de Blagnac et encombrants de Toulouse Métropole, contacts utiles, prix et devis gratuit.",
"Punaises de lit à Blagnac : que faire et qui contacter",
"Blagnac",
'''<p class="intro">Blagnac, commune de Toulouse Métropole à l'ouest de Toulouse, compte 27 604 habitants selon l'Insee (population municipale en vigueur) et a gagné environ 12,6 % d'habitants entre 2017 et 2023. Les punaises de lit y arrivent comme ailleurs : dans les bagages, les meubles et matelas d'occasion, lors d'un déménagement. Voici les bons réflexes et les contacts locaux si vous en trouvez chez vous.</p>
<h2>Une commune d'appartements et de locataires</h2>
<p>D'après les données Insee 2023, les appartements représentent environ 69,7 % des logements de Blagnac et les maisons 30,3 %. Environ 55,3 % des habitants sont locataires de leur logement. La population est plutôt jeune : l'âge médian est de 37 ans et les 15-24 ans représentent 13,2 % des habitants. Cela compte pour s'organiser :</p>
<ul>
<li><strong>En immeuble</strong>, les punaises peuvent passer d'un logement à l'autre par les gaines, les plinthes et les parties communes. Prévenez votre bailleur ou votre syndic sans attendre : un traitement isolé dans un seul appartement échoue souvent si les voisins sont touchés. Notre guide <a href="/punaises-de-lit-copropriete-syndic.html">copropriété : le rôle du syndic</a> détaille qui fait quoi.</li>
<li><strong>En location</strong>, le bailleur doit fournir un logement exempt de toute infestation d'espèces nuisibles et parasites (article 6 de la loi du 6 juillet 1989). Prévenez-le par écrit dès les premiers signes. Le détail figure dans notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire : qui paie ?</a></li>
<li><strong>Après un déménagement</strong>, fréquent dans une commune en croissance, inspectez les cartons, les meubles et la literie avant de les installer, surtout s'ils sont d'occasion.</li>
</ul>
<h2>Au retour d'un voyage</h2>
<p>Blagnac accueille l'aéroport Toulouse-Blagnac, et beaucoup d'habitants voyagent pour leurs loisirs ou leur travail. Les punaises de lit se transportent surtout dans les valises : au retour d'un hôtel ou d'une location, défaites la valise hors de la chambre, lavez les vêtements à 60 °C ou passez-les au sèche-linge chaud au moins 30 minutes, et aspirez la valise. Tous les conseils sont dans notre guide <a href="/punaises-de-lit-voyage-hotel.html">voyage et hôtel : ne pas les ramener</a>.</p>
<h2>Les premiers gestes, dès les premiers signes</h2>
<ol>
<li><strong>Confirmez</strong> : cherchez des insectes bruns de la taille d'un pépin de pomme, des petites taches noires sur les coutures du matelas et du sommier, des mues. Notre guide <a href="/reconnaitre-punaises-de-lit.html">reconnaître les punaises de lit</a> vous aide à faire le tri. Des piqûres seules ne suffisent pas à conclure (voir <a href="/piqures-punaises-de-lit.html">piqûres de punaises de lit</a>).</li>
<li><strong>Ne déplacez rien</strong> d'une pièce à l'autre et n'allez pas dormir ailleurs sans précaution : vous risquez d'étendre l'infestation.</li>
<li><strong>Lavez le linge à 60 °C</strong> ou passez-le au sèche-linge chaud au moins 30 minutes, puis rangez-le dans des sacs fermés, comme le recommande le site officiel stop-punaises.gouv.fr.</li>
<li><strong>N'utilisez pas d'insecticide en spray ou en diffuseur</strong> : ils dispersent les punaises sans les éliminer et peuvent être dangereux pour la santé (voir <a href="/terre-de-diatomee-insecticides-remedes-punaises-de-lit.html">ce qui marche et ce qui ne marche pas</a>).</li>
<li><strong>Faites établir un diagnostic</strong> par une entreprise certifiée, puis comparez les devis. Notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a> détaille la préparation.</li>
</ol>
<h2>Se débarrasser d'un matelas ou d'un meuble infesté à Blagnac</h2>
<p>Ne déposez jamais un matelas infesté sur le trottoir sans rendez-vous ni dans le local poubelles de l'immeuble : il peut être récupéré et contaminer un autre foyer. Emballez-le dans un film plastique fermé et rendez-le inutilisable (voir <a href="/faut-il-jeter-matelas-punaises-de-lit.html">faut-il jeter son matelas ?</a>). À Blagnac, les déchets relèvent de Toulouse Métropole :</p>
<ul>
<li><strong>Déchèterie de Blagnac</strong> : déchèterie grand public, 20 rue des Orfèvres, réservée aux particuliers. Le Pass déchèterie, gratuit, est obligatoire depuis le 1er mars 2024 (demande sur decoset.fr) et les dépôts sont limités à 3 m³ par jour et par usager. Les horaires sont publiés sur le site de Decoset, qui gère les déchèteries grand public de la métropole : vérifiez-les avant de vous déplacer.</li>
<li><strong>Collecte des encombrants</strong> : uniquement sur rendez-vous, en ligne sur le site de Toulouse Métropole ou au 0800 201 440 (appel gratuit) pour les communes de la métropole hors Toulouse. Les objets sont sortis au plus tôt la veille à 20 h, avec le numéro de demande visible, et seuls les objets déclarés sont enlevés. Précisez lors de la prise de rendez-vous qu'il s'agit d'un matelas emballé. C'est une solution utile si vous n'avez pas de véhicule.</li>
</ul>
<h2>Les contacts utiles à Blagnac et autour</h2>
<ul>
<li><strong>Mairie de Blagnac</strong> : 05 61 71 72 00, site mairie-blagnac.fr.</li>
<li><strong>Toulouse Métropole, déchets</strong> : 0800 201 440 pour les encombrants et les questions de collecte.</li>
<li><strong>ADIL de la Haute-Garonne</strong> : 4 rue Furgole, 31000 Toulouse, 05 61 22 46 22. Information juridique gratuite pour les locataires et les propriétaires, par exemple en cas de désaccord sur la prise en charge du traitement.</li>
<li><strong>Information nationale</strong> : 0806 706 806 (prix d'un appel local) et <a href="https://stop-punaises.gouv.fr/" rel="noopener">stop-punaises.gouv.fr</a>.</li>
<li><strong>Votre médecin ou votre pharmacien</strong> si les piqûres provoquent une forte réaction ou une gêne importante.</li>
</ul>
<h2>Combien coûte un traitement à Blagnac ?</h2>
<p>Aucune source publique ne donne de tarif propre à Blagnac : les fourchettes observées pour l'agglomération toulousaine servent de repère, et certaines entreprises ajoutent des frais de déplacement. Le prix dépend surtout de la surface, du nombre de pièces touchées, du degré d'infestation et de la méthode (chaleur, vapeur, cryogénie, produits biocides, souvent combinés). Nos fourchettes de prix, sourcées et mises à jour, sont dans le guide <a href="/prix-traitement-punaises-de-lit-toulouse.html">prix d'un traitement contre les punaises de lit à Toulouse</a>.</p>
<h2>Bien choisir l'entreprise</h2>
<ul>
<li>Exigez le <strong>certificat Certibiocide</strong> si l'entreprise utilise des produits biocides.</li>
<li>Demandez un <strong>diagnostic avant devis</strong> et un devis écrit détaillé : méthode, nombre de passages, délai entre les passages, garantie éventuelle.</li>
<li>Méfiez-vous des démarchages à domicile ou par téléphone, des prix annoncés sans visite et des demandes de paiement intégral avant intervention.</li>
</ul>
<p class="note">Sources consultées le 26 novembre 2026 : Insee, recensement 2023 (type de logement, statut d'occupation, structure par âge, évolution de la population, données reprises par villesavivre.fr) ; base Banatic du ministère de l'Intérieur (rattachement à Toulouse Métropole, population municipale, téléphone de la mairie) ; Toulouse Métropole, fiche de la déchèterie de Blagnac et pages déchèteries et encombrants ; stop-punaises.gouv.fr ; loi n° 89-462 du 6 juillet 1989, article 6. Tada House est un service de mise en relation, sans lien avec la mairie de Blagnac ni Toulouse Métropole.</p>''',
faq=[("Qui contacter à Blagnac en cas de punaises de lit ?","Pour le traitement, une entreprise de désinsectisation certifiée. Si vous êtes locataire, prévenez votre bailleur par écrit ; en immeuble, prévenez aussi le syndic. Pour vos droits, l'ADIL de la Haute-Garonne (05 61 22 46 22) informe gratuitement."),
("Comment jeter un matelas infesté à Blagnac ?","Emballez-le dans un film plastique fermé et rendez-le inutilisable, puis apportez-le à la déchèterie de Blagnac, 20 rue des Orfèvres, avec votre Pass déchèterie gratuit. Sans véhicule, prenez rendez-vous pour la collecte des encombrants au 0800 201 440 en précisant qu'il s'agit d'un matelas emballé. Ne le laissez jamais sur le trottoir sans rendez-vous."),
("Comment éviter de ramener des punaises de lit de voyage ?","Posez la valise sur un porte-bagages inspecté pendant le séjour, puis défaites-la hors de la chambre au retour. Lavez les vêtements à 60 °C ou passez-les au sèche-linge chaud au moins 30 minutes et aspirez la valise.")],
date='2026-11-26')

# 22. MURET (2026-12-14)
guide('punaises-de-lit-muret.html',
"Punaises de lit à Muret (31600) : que faire, qui contacter",
"Punaises de lit à Muret : premiers gestes en maison ou en appartement, droits des locataires, déchèterie du Muretain Agglo à Joffrery, encombrants, contacts utiles, prix et devis gratuit.",
"Punaises de lit à Muret : que faire et qui contacter",
"Muret",
'''<p class="intro">Muret, sous-préfecture de la Haute-Garonne au sud-ouest de Toulouse, compte 26 079 habitants selon l'Insee et a gagné environ 4,6 % d'habitants entre 2017 et 2023. Contrairement aux communes de Toulouse Métropole, elle fait partie du Muretain Agglo : les règles pour les déchèteries et les encombrants n'y sont pas les mêmes qu'à Toulouse. Voici les bons réflexes et les contacts locaux si vous trouvez des punaises de lit chez vous.</p>
<h2>Une commune partagée entre maisons et appartements</h2>
<p>D'après les données Insee 2023, les maisons représentent environ 53,1 % des logements de Muret et les appartements 46,9 %. Les habitants se répartissent presque à parts égales entre propriétaires (51,5 %) et locataires (48,5 %), et l'âge médian est de 43 ans. Un peu plus d'un logement sur cinq est un logement social (21 % des résidences principales au recensement de 2018, selon la fiche Insee de l'Observatoire national de la politique de la ville). Selon votre situation :</p>
<ul>
<li><strong>En maison</strong>, vous organisez vous-même le traitement. Vérifiez toutes les chambres, le canapé et les pièces où dorment les invités, et traitez la maison en une seule fois pour éviter que les punaises changent de pièce.</li>
<li><strong>En appartement</strong>, les punaises peuvent passer d'un logement à l'autre par les gaines, les plinthes et les parties communes. Prévenez votre bailleur ou votre syndic sans attendre (voir <a href="/punaises-de-lit-copropriete-syndic.html">copropriété : le rôle du syndic</a>).</li>
<li><strong>En location, y compris en logement social</strong>, le bailleur doit fournir un logement exempt de toute infestation d'espèces nuisibles et parasites (article 6 de la loi du 6 juillet 1989). Prévenez-le par écrit dès les premiers signes. Le détail figure dans notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire : qui paie ?</a></li>
</ul>
<h2>Les premiers gestes, dès les premiers signes</h2>
<ol>
<li><strong>Confirmez</strong> : cherchez des insectes bruns de la taille d'un pépin de pomme, des petites taches noires sur les coutures du matelas et du sommier, des mues. Notre guide <a href="/reconnaitre-punaises-de-lit.html">reconnaître les punaises de lit</a> vous aide à faire le tri. Des piqûres seules ne suffisent pas à conclure (voir <a href="/piqures-punaises-de-lit.html">piqûres de punaises de lit</a>).</li>
<li><strong>Ne déplacez rien</strong> d'une pièce à l'autre et n'allez pas dormir ailleurs sans précaution : vous risquez d'étendre l'infestation.</li>
<li><strong>Lavez le linge à 60 °C</strong> ou passez-le au sèche-linge chaud au moins 30 minutes, puis rangez-le dans des sacs fermés, comme le recommande le site officiel stop-punaises.gouv.fr.</li>
<li><strong>N'utilisez pas d'insecticide en spray ou en diffuseur</strong> : ils dispersent les punaises sans les éliminer et peuvent être dangereux pour la santé (voir <a href="/terre-de-diatomee-insecticides-remedes-punaises-de-lit.html">ce qui marche et ce qui ne marche pas</a>).</li>
<li><strong>Faites établir un diagnostic</strong> par une entreprise certifiée, puis comparez les devis. Notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a> détaille la préparation.</li>
</ol>
<h2>Se débarrasser d'un matelas ou d'un meuble infesté à Muret</h2>
<p>Ne déposez jamais un matelas infesté sur le trottoir en dehors d'une collecte prévue, ni dans un local poubelles : il peut être récupéré et contaminer un autre foyer. Emballez-le dans un film plastique fermé et rendez-le inutilisable (voir <a href="/faut-il-jeter-matelas-punaises-de-lit.html">faut-il jeter son matelas ?</a>). À Muret, les déchets relèvent du Muretain Agglo, pas de Toulouse Métropole : le Pass déchèterie de Decoset et le numéro 0800 201 440 ne s'appliquent pas ici.</p>
<ul>
<li><strong>Déchèterie de Muret</strong> : rue Jean-François Romieu, zone industrielle de Joffrery. L'accès est gratuit et réservé aux particuliers des communes du Muretain Agglo, après enregistrement de la plaque d'immatriculation de votre véhicule (formulaire sur le site de l'agglo). Horaires d'hiver, du 1er octobre au 31 mars : du lundi au vendredi de 9 h à 12 h et de 13 h 30 à 18 h, le samedi de 9 h à 18 h ; fermée le dimanche et les jours fériés. Les encombrants y sont acceptés.</li>
<li><strong>Collecte des encombrants</strong> : à Muret, elle est assurée par la commune et non par l'agglo. Renseignez-vous auprès de la mairie sur les dates et les modalités, et précisez qu'il s'agit d'un matelas emballé. C'est une solution utile si vous n'avez pas de véhicule.</li>
<li><strong>Service environnement du Muretain Agglo</strong> : 05 34 46 30 50 pour toute question sur les déchèteries et les collectes.</li>
</ul>
<h2>Les contacts utiles à Muret et autour</h2>
<ul>
<li><strong>Mairie de Muret</strong> : 27 rue Castelvielh, 05 61 51 95 95, site mairie-muret.fr.</li>
<li><strong>Le Muretain Agglo</strong> : 8 bis avenue Vincent Auriol, 05 34 46 30 30 (standard).</li>
<li><strong>ADIL de la Haute-Garonne</strong> : 4 rue Furgole, 31000 Toulouse, 05 61 22 46 22. Information juridique gratuite pour les locataires et les propriétaires, par exemple en cas de désaccord sur la prise en charge du traitement.</li>
<li><strong>Information nationale</strong> : 0806 706 806 (prix d'un appel local) et <a href="https://stop-punaises.gouv.fr/" rel="noopener">stop-punaises.gouv.fr</a>.</li>
<li><strong>Votre médecin ou votre pharmacien</strong> si les piqûres provoquent une forte réaction ou une gêne importante.</li>
</ul>
<h2>Combien coûte un traitement à Muret ?</h2>
<p>Aucune source publique ne donne de tarif propre à Muret : les fourchettes observées pour l'agglomération toulousaine servent de repère, et certaines entreprises basées à Toulouse ajoutent des frais de déplacement pour le Muretain. Le prix dépend surtout de la surface, du nombre de pièces touchées, du degré d'infestation et de la méthode (chaleur, vapeur, cryogénie, produits biocides, souvent combinés). Une maison avec plusieurs chambres coûte en général plus cher qu'un appartement. Nos fourchettes de prix, sourcées et mises à jour, sont dans le guide <a href="/prix-traitement-punaises-de-lit-toulouse.html">prix d'un traitement contre les punaises de lit à Toulouse</a>.</p>
<h2>Bien choisir l'entreprise</h2>
<ul>
<li>Exigez le <strong>certificat Certibiocide</strong> si l'entreprise utilise des produits biocides.</li>
<li>Demandez un <strong>diagnostic avant devis</strong> et un devis écrit détaillé : méthode, nombre de passages, délai entre les passages, frais de déplacement, garantie éventuelle.</li>
<li>Méfiez-vous des démarchages à domicile ou par téléphone, des prix annoncés sans visite et des demandes de paiement intégral avant intervention.</li>
</ul>
<p class="note">Sources consultées le 14 décembre 2026 : Insee, recensement 2023 (population, évolution 2017-2023, type de logement, statut d'occupation, âge médian, données reprises par villesavivre.fr) ; Insee, recensement 2018, fiche « logement » de l'Observatoire national de la politique de la ville (part des logements sociaux de la commune) ; base Banatic du ministère de l'Intérieur (statut de chef-lieu d'arrondissement, coordonnées de la mairie) ; Le Muretain Agglo, pages « Accéder en déchèterie », « Collecte des encombrants » et « Ma déchèterie » ; stop-punaises.gouv.fr ; loi n° 89-462 du 6 juillet 1989, article 6. Tada House est un service de mise en relation, sans lien avec la mairie de Muret ni le Muretain Agglo.</p>''',
faq=[("Qui contacter à Muret en cas de punaises de lit ?","Pour le traitement, une entreprise de désinsectisation certifiée. Si vous êtes locataire, prévenez votre bailleur par écrit ; en immeuble, prévenez aussi le syndic. Pour vos droits, l'ADIL de la Haute-Garonne (05 61 22 46 22) informe gratuitement. La mairie de Muret (05 61 51 95 95) peut vous orienter."),
("Comment jeter un matelas infesté à Muret ?","Emballez-le dans un film plastique fermé et rendez-le inutilisable, puis apportez-le à la déchèterie de Muret, rue Jean-François Romieu (zone de Joffrery), après avoir enregistré votre plaque d'immatriculation auprès du Muretain Agglo. Sans véhicule, renseignez-vous auprès de la mairie, qui assure la collecte des encombrants à Muret. Ne le laissez jamais sur le trottoir en dehors d'une collecte prévue."),
("Le Pass déchèterie de Toulouse Métropole fonctionne-t-il à Muret ?","Non. Muret fait partie du Muretain Agglo, qui gère ses propres déchèteries. L'accès à la déchèterie de Muret se fait après enregistrement de la plaque d'immatriculation de votre véhicule, gratuitement pour les particuliers des communes de l'agglo.")],
date='2026-12-14')

# 23. SAINT-ORENS-DE-GAMEVILLE (2026-12-17)
guide('punaises-de-lit-saint-orens-de-gameville.html',
"Punaises de lit à Saint-Orens-de-Gameville (31650) : que faire",
"Punaises de lit à Saint-Orens-de-Gameville : premiers gestes en maison ou en appartement, emménagement dans un logement neuf, droits des locataires, déchèteries et encombrants de Toulouse Métropole, contacts utiles, prix et devis gratuit.",
"Punaises de lit à Saint-Orens-de-Gameville : que faire et qui contacter",
"Saint-Orens-de-Gameville",
'''<p class="intro">Saint-Orens-de-Gameville, commune de Toulouse Métropole au sud-est de Toulouse, compte 14 646 habitants selon l'Insee (population municipale 2023). Sa population a fortement augmenté ces dernières années : environ 23,8 % d'habitants en plus entre 2017 et 2023. Les punaises de lit y arrivent comme ailleurs : dans les bagages, les meubles et matelas d'occasion, lors d'un déménagement. Voici les bons réflexes et les contacts locaux si vous en trouvez chez vous.</p>
<h2>Une commune de maisons qui accueille beaucoup de nouveaux habitants</h2>
<p>D'après les données Insee 2023, les maisons représentent environ 59,7 % des logements de Saint-Orens et les appartements 40,3 %. Environ 59,5 % des habitants sont propriétaires de leur logement et 40,5 % locataires. L'âge médian est de 43 ans, et près d'un habitant sur quatre a 65 ans ou plus (16,8 % de 65 à 79 ans et 7,3 % de 80 ans et plus). Selon votre situation :</p>
<ul>
<li><strong>En maison</strong>, vous organisez vous-même le traitement. Vérifiez toutes les chambres, le canapé et les pièces où dorment les invités, et faites traiter la maison en une seule fois pour éviter que les punaises changent de pièce.</li>
<li><strong>En appartement</strong>, y compris dans une résidence récente, les punaises peuvent passer d'un logement à l'autre par les gaines, les plinthes et les parties communes. Prévenez votre bailleur ou votre syndic sans attendre (voir <a href="/punaises-de-lit-copropriete-syndic.html">copropriété : le rôle du syndic</a>).</li>
<li><strong>En location</strong>, le bailleur doit fournir un logement exempt de toute infestation d'espèces nuisibles et parasites (article 6 de la loi du 6 juillet 1989). Prévenez-le par écrit dès les premiers signes. Le détail figure dans notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire : qui paie ?</a></li>
<li><strong>Pour un parent âgé</strong> qui vit seul, aidez-le à vérifier la literie, à laver le linge à 60 °C et à préparer le logement avant le passage du professionnel : ces gestes demandent du temps et de la force.</li>
</ul>
<h2>Emménager sans emporter de punaises de lit</h2>
<p>Un logement neuf n'est pas une protection : les punaises de lit ne viennent pas du bâtiment mais de ce que l'on y apporte. Dans une commune où beaucoup de foyers viennent d'emménager, le déménagement est un moment à risque. Inspectez les coutures du matelas, du sommier et du canapé avant de les charger, méfiez-vous des meubles et de la literie d'occasion, et défaites les cartons pièce par pièce en regardant les recoins. Si vous aviez des punaises dans votre ancien logement, faites-le traiter avant de partir et lavez tout le linge à 60 °C avant l'emménagement.</p>
<h2>Les premiers gestes, dès les premiers signes</h2>
<ol>
<li><strong>Confirmez</strong> : cherchez des insectes bruns de la taille d'un pépin de pomme, des petites taches noires sur les coutures du matelas et du sommier, des mues. Notre guide <a href="/reconnaitre-punaises-de-lit.html">reconnaître les punaises de lit</a> vous aide à faire le tri. Des piqûres seules ne suffisent pas à conclure (voir <a href="/piqures-punaises-de-lit.html">piqûres de punaises de lit</a>).</li>
<li><strong>Ne déplacez rien</strong> d'une pièce à l'autre et n'allez pas dormir ailleurs sans précaution : vous risquez d'étendre l'infestation.</li>
<li><strong>Lavez le linge à 60 °C</strong> ou passez-le au sèche-linge chaud au moins 30 minutes, puis rangez-le dans des sacs fermés, comme le recommande le site officiel stop-punaises.gouv.fr.</li>
<li><strong>N'utilisez pas d'insecticide en spray ou en diffuseur</strong> : ils dispersent les punaises sans les éliminer et peuvent être dangereux pour la santé (voir <a href="/terre-de-diatomee-insecticides-remedes-punaises-de-lit.html">ce qui marche et ce qui ne marche pas</a>).</li>
<li><strong>Faites établir un diagnostic</strong> par une entreprise certifiée, puis comparez les devis. Notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a> détaille la préparation.</li>
</ol>
<h2>Se débarrasser d'un matelas ou d'un meuble infesté à Saint-Orens</h2>
<p>Ne déposez jamais un matelas infesté sur le trottoir sans rendez-vous ni dans un local poubelles : il peut être récupéré et contaminer un autre foyer. Emballez-le dans un film plastique fermé et rendez-le inutilisable (voir <a href="/faut-il-jeter-matelas-punaises-de-lit.html">faut-il jeter son matelas ?</a>). À Saint-Orens, les déchets relèvent de Toulouse Métropole :</p>
<ul>
<li><strong>Déchèterie</strong> : la liste des déchèteries grand public publiée par Toulouse Métropole n'en compte pas sur la commune. La déchèterie de Labège, impasse de la Bourgade, dans la commune voisine, figure dans cette liste. Le Pass déchèterie, gratuit, est obligatoire depuis le 1er mars 2024 (demande sur decoset.fr) et donne accès à l'ensemble des déchèteries de Decoset, qui gère les déchèteries grand public de la métropole. Vérifiez les horaires sur le site de Decoset avant de vous déplacer.</li>
<li><strong>Collecte des encombrants</strong> : depuis le 1er avril 2025, le service est le même dans toutes les communes de la métropole. Elle se fait uniquement sur rendez-vous, en ligne sur le site de Toulouse Métropole ou au 0800 201 440 (appel gratuit). Précisez lors de la prise de rendez-vous qu'il s'agit d'un matelas emballé. C'est une solution utile si vous n'avez pas de véhicule.</li>
</ul>
<h2>Les contacts utiles à Saint-Orens et autour</h2>
<ul>
<li><strong>Mairie de Saint-Orens-de-Gameville</strong> : 46 avenue de Gameville, 05 61 39 00 00, site ville-saint-orens.fr.</li>
<li><strong>Toulouse Métropole, déchets</strong> : 0800 201 440 pour les encombrants et les questions de collecte.</li>
<li><strong>ADIL de la Haute-Garonne</strong> : 4 rue Furgole, 31000 Toulouse, 05 61 22 46 22. Information juridique gratuite pour les locataires et les propriétaires, par exemple en cas de désaccord sur la prise en charge du traitement.</li>
<li><strong>Information nationale</strong> : 0806 706 806 (prix d'un appel local) et <a href="https://stop-punaises.gouv.fr/" rel="noopener">stop-punaises.gouv.fr</a>.</li>
<li><strong>Votre médecin ou votre pharmacien</strong> si les piqûres provoquent une forte réaction ou une gêne importante.</li>
</ul>
<h2>Combien coûte un traitement à Saint-Orens ?</h2>
<p>Aucune source publique ne donne de tarif propre à Saint-Orens-de-Gameville : les fourchettes observées pour l'agglomération toulousaine servent de repère, et certaines entreprises ajoutent des frais de déplacement. Le prix dépend surtout de la surface, du nombre de pièces touchées, du degré d'infestation et de la méthode (chaleur, vapeur, cryogénie, produits biocides, souvent combinés). Une maison avec plusieurs chambres coûte en général plus cher qu'un appartement. Nos fourchettes de prix, sourcées et mises à jour, sont dans le guide <a href="/prix-traitement-punaises-de-lit-toulouse.html">prix d'un traitement contre les punaises de lit à Toulouse</a>.</p>
<h2>Bien choisir l'entreprise</h2>
<ul>
<li>Exigez le <strong>certificat Certibiocide</strong> si l'entreprise utilise des produits biocides.</li>
<li>Demandez un <strong>diagnostic avant devis</strong> et un devis écrit détaillé : méthode, nombre de passages, délai entre les passages, frais de déplacement, garantie éventuelle.</li>
<li>Méfiez-vous des démarchages à domicile ou par téléphone, des prix annoncés sans visite et des demandes de paiement intégral avant intervention.</li>
</ul>
<p class="note">Sources consultées le 17 décembre 2026 : Insee, recensement 2023 (population, évolution 2017-2023, type de logement, statut d'occupation, âge médian, structure par âge, données reprises par villesavivre.fr) ; base Banatic du ministère de l'Intérieur (rattachement à Toulouse Métropole, population municipale, coordonnées de la mairie) ; Toulouse Métropole, pages « Les déchèteries », « Déchèterie de Labège » et page de la commune de Saint-Orens-de-Gameville (collecte des encombrants) ; stop-punaises.gouv.fr ; loi n° 89-462 du 6 juillet 1989, article 6. Tada House est un service de mise en relation, sans lien avec la mairie de Saint-Orens-de-Gameville ni Toulouse Métropole.</p>''',
faq=[("Qui contacter à Saint-Orens-de-Gameville en cas de punaises de lit ?","Pour le traitement, une entreprise de désinsectisation certifiée. Si vous êtes locataire, prévenez votre bailleur par écrit ; en immeuble, prévenez aussi le syndic. Pour vos droits, l'ADIL de la Haute-Garonne (05 61 22 46 22) informe gratuitement. La mairie (05 61 39 00 00) peut vous orienter."),
("Comment jeter un matelas infesté à Saint-Orens ?","Emballez-le dans un film plastique fermé et rendez-le inutilisable. Apportez-le dans une déchèterie de Decoset, par exemple celle de Labège, impasse de la Bourgade, avec votre Pass déchèterie gratuit. Sans véhicule, prenez rendez-vous pour la collecte des encombrants au 0800 201 440 en précisant qu'il s'agit d'un matelas emballé. Ne le laissez jamais sur le trottoir sans rendez-vous."),
("Un logement neuf peut-il avoir des punaises de lit ?","Oui, si elles y sont apportées : les punaises de lit voyagent dans les bagages, les meubles, les matelas et les cartons. Un bâtiment récent ne les empêche pas de s'installer ni de passer d'un logement à l'autre. Inspectez vos affaires avant d'emménager, surtout les meubles et la literie d'occasion.")],
date='2026-12-17')

# 24. PLAISANCE-DU-TOUCH (2026-12-24)
guide('punaises-de-lit-plaisance-du-touch.html',
"Punaises de lit à Plaisance-du-Touch (31830) : que faire",
"Punaises de lit à Plaisance-du-Touch : premiers gestes en maison ou en appartement, droits des locataires, déchèterie de la rue du Docteur Charcot, encombrants du Grand Ouest Toulousain, contacts utiles, prix et devis gratuit.",
"Punaises de lit à Plaisance-du-Touch : que faire et qui contacter",
"Plaisance-du-Touch",
'''<p class="intro">Plaisance-du-Touch, à l'ouest de Toulouse, compte 21 079 habitants selon l'Insee (population municipale 2023), contre 18 715 en 2017, soit environ 12,6 % d'habitants en plus en six ans. La commune ne fait pas partie de Toulouse Métropole : elle appartient au Grand Ouest Toulousain, qui gère la collecte des déchets de ses neuf communes. Les contacts pour les encombrants ne sont donc pas ceux de Toulouse. Voici les bons réflexes et les contacts locaux si vous trouvez des punaises de lit chez vous.</p>
<h2>Une commune de maisons, surtout habitées par leurs propriétaires</h2>
<p>D'après les données Insee 2023, les maisons représentent environ 72 % des logements de Plaisance-du-Touch et les appartements 28 %. Environ 64,4 % des habitants sont propriétaires de leur logement et 35,6 % locataires. L'âge médian est de 40 ans ; 11 % des habitants ont de 65 à 79 ans et 4,6 % ont 80 ans ou plus. Selon votre situation :</p>
<ul>
<li><strong>En maison</strong>, c'est vous qui organisez et payez le traitement si vous êtes propriétaire. Vérifiez toutes les chambres, le canapé et la pièce où dorment les invités, et faites traiter la maison en une seule fois pour éviter que les punaises changent de pièce. Une maison avec plusieurs chambres demande plus de préparation : prévoyez du temps pour laver et ensacher le linge avant le passage du professionnel.</li>
<li><strong>En appartement</strong>, les punaises peuvent passer d'un logement à l'autre par les gaines, les plinthes et les parties communes. Prévenez votre bailleur ou votre syndic sans attendre (voir <a href="/punaises-de-lit-copropriete-syndic.html">copropriété : le rôle du syndic</a>).</li>
<li><strong>En location</strong>, le bailleur doit fournir un logement exempt de toute infestation d'espèces nuisibles et parasites (article 6 de la loi du 6 juillet 1989). Prévenez-le par écrit dès les premiers signes. Le détail figure dans notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire : qui paie ?</a></li>
<li><strong>Si vous louez une chambre ou hébergez souvent de la famille</strong>, inspectez la literie de la chambre d'amis après chaque séjour : les punaises de lit voyagent dans les bagages (voir <a href="/punaises-de-lit-voyage-hotel.html">voyage et hôtel</a>).</li>
</ul>
<h2>Les premiers gestes, dès les premiers signes</h2>
<ol>
<li><strong>Confirmez</strong> : cherchez des insectes bruns de la taille d'un pépin de pomme, des petites taches noires sur les coutures du matelas et du sommier, des mues. Notre guide <a href="/reconnaitre-punaises-de-lit.html">reconnaître les punaises de lit</a> vous aide à faire le tri. Des piqûres seules ne suffisent pas à conclure (voir <a href="/piqures-punaises-de-lit.html">piqûres de punaises de lit</a>).</li>
<li><strong>Ne déplacez rien</strong> d'une pièce à l'autre et n'allez pas dormir ailleurs sans précaution : vous risquez d'étendre l'infestation.</li>
<li><strong>Lavez le linge à 60 °C</strong> ou passez-le au sèche-linge chaud au moins 30 minutes, puis rangez-le dans des sacs fermés, comme le recommande le site officiel stop-punaises.gouv.fr.</li>
<li><strong>N'utilisez pas d'insecticide en spray ou en diffuseur</strong> : ils dispersent les punaises sans les éliminer et peuvent être dangereux pour la santé (voir <a href="/terre-de-diatomee-insecticides-remedes-punaises-de-lit.html">ce qui marche et ce qui ne marche pas</a>).</li>
<li><strong>Faites établir un diagnostic</strong> par une entreprise certifiée, puis comparez les devis. Notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a> détaille la préparation.</li>
</ol>
<h2>Se débarrasser d'un matelas ou d'un meuble infesté à Plaisance-du-Touch</h2>
<p>Ne déposez jamais un matelas infesté sur le trottoir sans rendez-vous ni dans un local poubelles : il peut être récupéré et contaminer un autre foyer. Emballez-le dans un film plastique fermé et rendez-le inutilisable (voir <a href="/faut-il-jeter-matelas-punaises-de-lit.html">faut-il jeter son matelas ?</a>). À Plaisance-du-Touch, la collecte relève du Grand Ouest Toulousain, mais la déchèterie de la commune fait partie du réseau de Decoset :</p>
<ul>
<li><strong>Déchèterie de Plaisance-du-Touch</strong> : 2 rue du Docteur Charcot. Elle est réservée aux particuliers, avec un véhicule de tourisme (remorque possible) et un volume total de 3 m³ par jour et par usager. Les éléments d'ameublement y sont acceptés ; pour un matelas, demandez sur place dans quelle benne le déposer. Le Pass déchèterie, gratuit, est obligatoire depuis le 1er mars 2024 (demande sur decoset.fr). Vérifiez les horaires sur le site de Decoset avant de vous déplacer.</li>
<li><strong>Collecte des encombrants</strong> : le Grand Ouest Toulousain propose un enlèvement des encombrants sur rendez-vous au 05 34 55 46 10. Son guide du tri cite les matelas parmi les encombrants. Précisez lors de l'appel qu'il s'agit d'un matelas emballé. C'est une solution utile si vous n'avez pas de véhicule. Le numéro 0800 201 440 de Toulouse Métropole ne concerne pas Plaisance-du-Touch.</li>
</ul>
<h2>Les contacts utiles à Plaisance-du-Touch et autour</h2>
<ul>
<li><strong>Mairie de Plaisance-du-Touch</strong> : rue Maubec, 05 62 13 52 52, site plaisancedutouch.fr.</li>
<li><strong>Le Grand Ouest Toulousain, service déchets</strong> : 10 rue François-Arago, 31830 Plaisance-du-Touch, 05 34 55 46 10 (encombrants, bacs, jours de collecte).</li>
<li><strong>ADIL de la Haute-Garonne</strong> : 4 rue Furgole, 31000 Toulouse, 05 61 22 46 22. Information juridique gratuite pour les locataires et les propriétaires, par exemple en cas de désaccord sur la prise en charge du traitement.</li>
<li><strong>Information nationale</strong> : 0806 706 806 (prix d'un appel local) et <a href="https://stop-punaises.gouv.fr/" rel="noopener">stop-punaises.gouv.fr</a>.</li>
<li><strong>Votre médecin ou votre pharmacien</strong> si les piqûres provoquent une forte réaction ou une gêne importante.</li>
</ul>
<h2>Combien coûte un traitement à Plaisance-du-Touch ?</h2>
<p>Aucune source publique ne donne de tarif propre à Plaisance-du-Touch : les fourchettes observées pour l'agglomération toulousaine servent de repère, et certaines entreprises basées à Toulouse ajoutent des frais de déplacement. Le prix dépend surtout de la surface, du nombre de pièces touchées, du degré d'infestation et de la méthode (chaleur, vapeur, cryogénie, produits biocides, souvent combinés). Une maison avec plusieurs chambres coûte en général plus cher qu'un appartement. Nos fourchettes de prix, sourcées et mises à jour, sont dans le guide <a href="/prix-traitement-punaises-de-lit-toulouse.html">prix d'un traitement contre les punaises de lit à Toulouse</a>.</p>
<h2>Bien choisir l'entreprise</h2>
<ul>
<li>Exigez le <strong>certificat Certibiocide</strong> si l'entreprise utilise des produits biocides.</li>
<li>Demandez un <strong>diagnostic avant devis</strong> et un devis écrit détaillé : méthode, nombre de passages, délai entre les passages, frais de déplacement, garantie éventuelle.</li>
<li>Méfiez-vous des démarchages à domicile ou par téléphone, des prix annoncés sans visite et des demandes de paiement intégral avant intervention.</li>
</ul>
<p class="note">Sources consultées le 24 décembre 2026 : Insee, populations de référence 2023 (population municipale 2023 et 2017) ; Insee, recensement 2023 (type de logement, statut d'occupation, âge médian, structure par âge, données reprises par villesavivre.fr) ; base Banatic du ministère de l'Intérieur (coordonnées de la mairie) ; Ville de Plaisance-du-Touch, page « Gestion des déchets » ; Le Grand Ouest Toulousain, présentation de l'agglomération (juillet 2026) et guide du tri ; Toulouse Métropole, pages « Les déchèteries » et « Déchèterie Plaisance-du-Touch » ; stop-punaises.gouv.fr ; loi n° 89-462 du 6 juillet 1989, article 6. Tada House est un service de mise en relation, sans lien avec la mairie de Plaisance-du-Touch, Le Grand Ouest Toulousain ni Decoset.</p>''',
faq=[("Qui contacter à Plaisance-du-Touch en cas de punaises de lit ?","Pour le traitement, une entreprise de désinsectisation certifiée. Si vous êtes locataire, prévenez votre bailleur par écrit ; en immeuble, prévenez aussi le syndic. Pour vos droits, l'ADIL de la Haute-Garonne (05 61 22 46 22) informe gratuitement. La mairie (05 62 13 52 52) peut vous orienter."),
("Comment jeter un matelas infesté à Plaisance-du-Touch ?","Emballez-le dans un film plastique fermé et rendez-le inutilisable. Apportez-le à la déchèterie de Plaisance-du-Touch, 2 rue du Docteur Charcot, avec votre Pass déchèterie gratuit. Sans véhicule, prenez rendez-vous pour l'enlèvement des encombrants auprès du Grand Ouest Toulousain au 05 34 55 46 10 en précisant qu'il s'agit d'un matelas emballé. Ne le laissez jamais sur le trottoir sans rendez-vous."),
("Plaisance-du-Touch fait-elle partie de Toulouse Métropole ?","Non. Plaisance-du-Touch appartient au Grand Ouest Toulousain, qui organise la collecte des déchets et des encombrants de ses communes. Le numéro des encombrants de Toulouse Métropole (0800 201 440) ne s'applique donc pas ; appelez le 05 34 55 46 10.")],
date='2026-12-24')

# 25. PORTET-SUR-GARONNE (2026-12-28)
guide('punaises-de-lit-portet-sur-garonne.html',
"Punaises de lit à Portet-sur-Garonne (31120) : que faire",
"Punaises de lit à Portet-sur-Garonne : premiers gestes en maison, aide aux proches âgés, droits des locataires, déchèteries du Muretain Agglo (Roques, Muret), encombrants sur rendez-vous, contacts utiles, prix et devis gratuit.",
"Punaises de lit à Portet-sur-Garonne : que faire et qui contacter",
"Portet-sur-Garonne",
'''<p class="intro">Portet-sur-Garonne, au sud de Toulouse, compte 9 782 habitants selon l'Insee (population municipale 2023), un chiffre presque stable depuis 2017 (9 721). La commune ne fait pas partie de Toulouse Métropole : elle appartient au Muretain Agglo, qui gère les déchèteries de son territoire, et c'est la commune qui organise la collecte des encombrants. Les contacts et le Pass déchèterie de Toulouse ne s'appliquent donc pas. Voici les bons réflexes et les contacts locaux si vous trouvez des punaises de lit chez vous.</p>
<h2>Une commune de maisons, avec beaucoup d'habitants âgés</h2>
<p>D'après les données Insee 2023, les maisons représentent environ 79,6 % des logements de Portet-sur-Garonne et les appartements 20,4 %. Environ 62,8 % des habitants sont propriétaires de leur logement et 37,2 % locataires. L'âge médian est de 42 ans, et plus d'un habitant sur cinq a 65 ans ou plus (14,2 % de 65 à 79 ans et 7 % de 80 ans et plus). Selon votre situation :</p>
<ul>
<li><strong>En maison</strong>, c'est vous qui organisez et payez le traitement si vous êtes propriétaire. Vérifiez toutes les chambres, le canapé et la pièce où dorment les invités, et faites traiter la maison en une seule fois pour éviter que les punaises changent de pièce. Une grande maison demande plus de préparation : prévoyez du temps pour laver et ensacher le linge avant le passage du professionnel.</li>
<li><strong>En appartement</strong>, les punaises peuvent passer d'un logement à l'autre par les gaines, les plinthes et les parties communes. Prévenez votre bailleur ou votre syndic sans attendre (voir <a href="/punaises-de-lit-copropriete-syndic.html">copropriété : le rôle du syndic</a>).</li>
<li><strong>En location</strong>, le bailleur doit fournir un logement exempt de toute infestation d'espèces nuisibles et parasites (article 6 de la loi du 6 juillet 1989). Prévenez-le par écrit dès les premiers signes. Le détail figure dans notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire : qui paie ?</a></li>
<li><strong>Pour un parent âgé</strong> qui vit seul, aidez-le à vérifier la literie, à laver le linge à 60 °C et à préparer le logement avant le passage du professionnel : ces gestes demandent du temps et de la force. Restez attentif aux démarcheurs qui proposent un traitement immédiat à domicile.</li>
</ul>
<h2>Les premiers gestes, dès les premiers signes</h2>
<ol>
<li><strong>Confirmez</strong> : cherchez des insectes bruns de la taille d'un pépin de pomme, des petites taches noires sur les coutures du matelas et du sommier, des mues. Notre guide <a href="/reconnaitre-punaises-de-lit.html">reconnaître les punaises de lit</a> vous aide à faire le tri. Des piqûres seules ne suffisent pas à conclure (voir <a href="/piqures-punaises-de-lit.html">piqûres de punaises de lit</a>).</li>
<li><strong>Ne déplacez rien</strong> d'une pièce à l'autre et n'allez pas dormir ailleurs sans précaution : vous risquez d'étendre l'infestation.</li>
<li><strong>Lavez le linge à 60 °C</strong> ou passez-le au sèche-linge chaud au moins 30 minutes, puis rangez-le dans des sacs fermés, comme le recommande le site officiel stop-punaises.gouv.fr.</li>
<li><strong>N'utilisez pas d'insecticide en spray ou en diffuseur</strong> : ils dispersent les punaises sans les éliminer et peuvent être dangereux pour la santé (voir <a href="/terre-de-diatomee-insecticides-remedes-punaises-de-lit.html">ce qui marche et ce qui ne marche pas</a>).</li>
<li><strong>Faites établir un diagnostic</strong> par une entreprise certifiée, puis comparez les devis. Notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a> détaille la préparation.</li>
</ol>
<h2>Se débarrasser d'un matelas ou d'un meuble infesté à Portet-sur-Garonne</h2>
<p>Ne déposez jamais un matelas infesté sur le trottoir en dehors d'une collecte prévue ni dans un local poubelles : il peut être récupéré et contaminer un autre foyer. Emballez-le dans un film plastique fermé et rendez-le inutilisable (voir <a href="/faut-il-jeter-matelas-punaises-de-lit.html">faut-il jeter son matelas ?</a>). À Portet-sur-Garonne :</p>
<ul>
<li><strong>Déchèterie de Roques</strong> : 1 chemin de la Plaine des Lacs, à Roques. Le Muretain Agglo la réserve aux particuliers de sept communes, dont Portet-sur-Garonne, munis d'une carte d'accès à retirer à l'accueil de la déchèterie.</li>
<li><strong>Déchèteries de Muret et de Labarthe-sur-Lèze</strong> : également ouvertes aux habitants de Portet-sur-Garonne, sur simple enregistrement de la plaque d'immatriculation (formulaire sur le site du Muretain Agglo). La déchèterie de Muret se trouve rue Jean-François Romieu, dans la zone de Joffrery.</li>
<li><strong>Horaires d'hiver</strong> (du 1er octobre au 31 mars) annoncés par le Muretain Agglo pour ces déchèteries : du lundi au vendredi de 9 h à 12 h et de 13 h 30 à 18 h, le samedi de 9 h à 18 h ; fermées le dimanche et les jours fériés. Vérifiez avant de vous déplacer.</li>
<li><strong>Collecte des encombrants</strong> : à Portet-sur-Garonne, elle est assurée par la commune et non par l'agglo. La prise de rendez-vous se fait en ligne depuis le site de la mairie (rubrique « Collecte des encombrants »). Les encombrants se sortent la veille au soir du ramassage. Précisez qu'il s'agit d'un matelas emballé. Pour toute question sur les déchets, le service environnement du Muretain Agglo répond au 05 34 46 30 50.</li>
</ul>
<h2>Les contacts utiles à Portet-sur-Garonne et autour</h2>
<ul>
<li><strong>Mairie de Portet-sur-Garonne</strong> : 1 rue de l'Hôtel de Ville, 05 61 72 00 15, site portetgaronne.fr. Ouverte du lundi au vendredi de 9 h à 12 h et de 13 h 30 à 18 h, ainsi que les 1er et 3e samedis du mois de 9 h à 12 h (hors vacances scolaires).</li>
<li><strong>Le Muretain Agglo</strong> : 05 34 46 30 30 (standard) et 05 34 46 30 50 (déchets).</li>
<li><strong>ADIL de la Haute-Garonne</strong> : 4 rue Furgole, 31000 Toulouse, 05 61 22 46 22. Information juridique gratuite pour les locataires et les propriétaires, par exemple en cas de désaccord sur la prise en charge du traitement.</li>
<li><strong>Information nationale</strong> : 0806 706 806 (prix d'un appel local) et <a href="https://stop-punaises.gouv.fr/" rel="noopener">stop-punaises.gouv.fr</a>.</li>
<li><strong>Votre médecin ou votre pharmacien</strong> si les piqûres provoquent une forte réaction ou une gêne importante.</li>
</ul>
<h2>Combien coûte un traitement à Portet-sur-Garonne ?</h2>
<p>Aucune source publique ne donne de tarif propre à Portet-sur-Garonne : les fourchettes observées pour l'agglomération toulousaine servent de repère, et certaines entreprises basées à Toulouse ajoutent des frais de déplacement. Le prix dépend surtout de la surface, du nombre de pièces touchées, du degré d'infestation et de la méthode (chaleur, vapeur, cryogénie, produits biocides, souvent combinés). Une maison avec plusieurs chambres coûte en général plus cher qu'un appartement. Nos fourchettes de prix, sourcées et mises à jour, sont dans le guide <a href="/prix-traitement-punaises-de-lit-toulouse.html">prix d'un traitement contre les punaises de lit à Toulouse</a>.</p>
<h2>Bien choisir l'entreprise</h2>
<ul>
<li>Exigez le <strong>certificat Certibiocide</strong> si l'entreprise utilise des produits biocides.</li>
<li>Demandez un <strong>diagnostic avant devis</strong> et un devis écrit détaillé : méthode, nombre de passages, délai entre les passages, frais de déplacement, garantie éventuelle.</li>
<li>Méfiez-vous des démarchages à domicile ou par téléphone, des prix annoncés sans visite et des demandes de paiement intégral avant intervention.</li>
</ul>
<p class="note">Sources consultées le 28 décembre 2026 : Insee, populations de référence 2023 (population municipale 2023 et 2017) ; Insee, recensement 2023 (type de logement, statut d'occupation, âge médian, structure par âge, données reprises par villesavivre.fr) ; base Banatic du ministère de l'Intérieur (rattachement au Muretain Agglo, coordonnées de la mairie) ; Le Muretain Agglo, pages « Inscription en déchetterie » et « Inscription à la collecte des encombrants » ; Ville de Portet-sur-Garonne, page « Collecte des déchets et bonnes pratiques » ; stop-punaises.gouv.fr ; loi n° 89-462 du 6 juillet 1989, article 6. Tada House est un service de mise en relation, sans lien avec la mairie de Portet-sur-Garonne ni le Muretain Agglo.</p>''',
faq=[("Qui contacter à Portet-sur-Garonne en cas de punaises de lit ?","Pour le traitement, une entreprise de désinsectisation certifiée. Si vous êtes locataire, prévenez votre bailleur par écrit ; en immeuble, prévenez aussi le syndic. Pour vos droits, l'ADIL de la Haute-Garonne (05 61 22 46 22) informe gratuitement. La mairie (05 61 72 00 15) peut vous orienter."),
("Comment jeter un matelas infesté à Portet-sur-Garonne ?","Emballez-le dans un film plastique fermé et rendez-le inutilisable. Apportez-le à la déchèterie de Roques (carte d'accès à retirer à l'accueil) ou à celle de Muret (après enregistrement de votre plaque d'immatriculation). Sans véhicule, prenez rendez-vous pour la collecte des encombrants de la commune depuis le site de la mairie, en précisant qu'il s'agit d'un matelas emballé. Ne le laissez jamais sur le trottoir en dehors d'une collecte prévue."),
("Le Pass déchèterie de Toulouse Métropole fonctionne-t-il à Portet-sur-Garonne ?","Non. Portet-sur-Garonne fait partie du Muretain Agglo, qui gère ses propres déchèteries. Les habitants y accèdent avec une carte d'accès (Roques) ou après enregistrement de leur plaque d'immatriculation (Muret, Labarthe-sur-Lèze).")],
date='2026-12-28')

# 26. AUCAMVILLE (2026-12-31)
guide('punaises-de-lit-aucamville.html',
"Punaises de lit à Aucamville (31140) : que faire",
"Punaises de lit à Aucamville : premiers gestes en appartement ou en maison, déménagement et meubles d'occasion, droits des locataires, déchèterie de Saint-Alban, encombrants de Toulouse Métropole, contacts utiles, prix et devis gratuit.",
"Punaises de lit à Aucamville : que faire et qui contacter",
"Aucamville",
"""<p class="intro">Aucamville, commune de Toulouse Métropole au nord de Toulouse, compte 9 623 habitants selon l'Insee (population municipale 2023), contre 8 408 en 2017, soit environ 14,5 % d'habitants en plus en six ans. Sur à peine 400 hectares, c'est une commune dense et jeune, où près d'un habitant sur deux est locataire. Les punaises de lit y arrivent comme ailleurs : dans les bagages, les meubles et matelas d'occasion, lors d'un déménagement. Voici les bons réflexes et les contacts locaux si vous en trouvez chez vous.</p>
<h2>Une commune jeune, partagée entre locataires et propriétaires</h2>
<p>D'après les données Insee 2023, les appartements représentent environ 51,6 % des logements d'Aucamville et les maisons 48,4 %. Environ 52,2 % des habitants sont propriétaires de leur logement et 47,8 % locataires. L'âge médian est de 36 ans, et près d'un habitant sur quatre a entre 25 et 39 ans (24,7 %). Selon votre situation :</p>
<ul>
<li><strong>En appartement</strong>, les punaises peuvent passer d'un logement à l'autre par les gaines, les plinthes et les parties communes. Prévenez votre bailleur ou votre syndic sans attendre (voir <a href="/punaises-de-lit-copropriete-syndic.html">copropriété : le rôle du syndic</a>).</li>
<li><strong>En location</strong>, le bailleur doit fournir un logement exempt de toute infestation d'espèces nuisibles et parasites (article 6 de la loi du 6 juillet 1989). Prévenez-le par écrit dès les premiers signes. Le détail figure dans notre guide <a href="/punaises-de-lit-locataire-proprietaire.html">locataire ou propriétaire : qui paie ?</a></li>
<li><strong>En maison</strong>, c'est vous qui organisez et payez le traitement si vous êtes propriétaire. Vérifiez toutes les chambres, le canapé et la pièce où dorment les invités, et faites traiter la maison en une seule fois pour éviter que les punaises changent de pièce.</li>
<li><strong>En colocation ou en logement étudiant</strong>, prévenez tous les occupants : un traitement ne fonctionne que si tout le logement est préparé en même temps (voir <a href="/punaises-de-lit-etudiants-toulouse.html">étudiants : résidence, Crous, colocation</a>).</li>
</ul>
<h2>Déménagement et meubles d'occasion : les moments à risque</h2>
<p>Dans une commune qui gagne des habitants et où près de la moitié des foyers sont locataires, les arrivées et les départs sont fréquents. Les punaises de lit ne viennent pas du logement mais de ce que l'on y apporte. Avant d'acheter ou de récupérer un matelas, un sommier, un canapé ou une tête de lit d'occasion, inspectez les coutures, les angles et les fentes à la lampe. Méfiez-vous des meubles laissés sur le trottoir. Lors d'un emménagement, défaites les cartons pièce par pièce en regardant les recoins, et lavez à 60 °C le linge qui a voyagé. Si vous aviez des punaises dans votre ancien logement, faites-le traiter avant de partir.</p>
<h2>Les premiers gestes, dès les premiers signes</h2>
<ol>
<li><strong>Confirmez</strong> : cherchez des insectes bruns de la taille d'un pépin de pomme, des petites taches noires sur les coutures du matelas et du sommier, des mues. Notre guide <a href="/reconnaitre-punaises-de-lit.html">reconnaître les punaises de lit</a> vous aide à faire le tri. Des piqûres seules ne suffisent pas à conclure (voir <a href="/piqures-punaises-de-lit.html">piqûres de punaises de lit</a>).</li>
<li><strong>Ne déplacez rien</strong> d'une pièce à l'autre et n'allez pas dormir ailleurs sans précaution : vous risquez d'étendre l'infestation.</li>
<li><strong>Lavez le linge à 60 °C</strong> ou passez-le au sèche-linge chaud au moins 30 minutes, puis rangez-le dans des sacs fermés, comme le recommande le site officiel stop-punaises.gouv.fr.</li>
<li><strong>N'utilisez pas d'insecticide en spray ou en diffuseur</strong> : ils dispersent les punaises sans les éliminer et peuvent être dangereux pour la santé (voir <a href="/terre-de-diatomee-insecticides-remedes-punaises-de-lit.html">ce qui marche et ce qui ne marche pas</a>).</li>
<li><strong>Faites établir un diagnostic</strong> par une entreprise certifiée, puis comparez les devis. Notre guide <a href="/que-faire-punaises-de-lit.html">que faire en attendant le professionnel</a> détaille la préparation.</li>
</ol>
<h2>Se débarrasser d'un matelas ou d'un meuble infesté à Aucamville</h2>
<p>Ne déposez jamais un matelas infesté sur le trottoir sans rendez-vous ni dans un local poubelles : il peut être récupéré et contaminer un autre foyer. Emballez-le dans un film plastique fermé et rendez-le inutilisable (voir <a href="/faut-il-jeter-matelas-punaises-de-lit.html">faut-il jeter son matelas ?</a>). À Aucamville, les déchets relèvent de Toulouse Métropole :</p>
<ul>
<li><strong>Déchèterie de Saint-Alban</strong> : 2 impasse Jean Rouquette, 31140 Saint-Alban, dans la commune voisine. La liste des déchèteries grand public de Toulouse Métropole n'en compte pas sur la commune d'Aucamville, et la mairie renvoie vers celle de Saint-Alban. Elle est réservée aux particuliers, avec un véhicule de tourisme (remorque possible) et un volume total de 3 m³ par jour et par usager. Les éléments d'ameublement y sont acceptés ; pour un matelas, demandez sur place dans quelle benne le déposer. Le Pass déchèterie, gratuit, est obligatoire depuis le 1er mars 2024 (demande sur decoset.fr) et donne accès à l'ensemble des déchèteries de Decoset. Vérifiez les horaires sur le site de Decoset avant de vous déplacer.</li>
<li><strong>Collecte des encombrants</strong> : depuis le 1er avril 2025, le service est le même dans toutes les communes de la métropole. Elle se fait uniquement sur rendez-vous, en ligne sur le site de Toulouse Métropole ou auprès de Toulouse Métropole Interventions au 0800 201 440 (appel gratuit, du lundi au vendredi de 8 h 30 à 12 h 30 et de 13 h 30 à 17 h). Les objets se sortent à l'adresse indiquée la veille de la collecte, à partir de 20 h, et ne doivent pas dépasser 50 kg. Précisez lors de la prise de rendez-vous qu'il s'agit d'un matelas emballé. Un dépôt sur la voie publique sans rendez-vous est un dépôt sauvage, passible d'une amende pouvant aller jusqu'à 1 500 €.</li>
</ul>
<h2>Les contacts utiles à Aucamville et autour</h2>
<ul>
<li><strong>Mairie d'Aucamville</strong> : place Jean Bazerque, 05 62 75 94 94, site ville-aucamville.fr.</li>
<li><strong>Toulouse Métropole Interventions</strong> : 0800 201 440 pour les encombrants et les questions de collecte.</li>
<li><strong>ADIL de la Haute-Garonne</strong> : 4 rue Furgole, 31000 Toulouse, 05 61 22 46 22. Information juridique gratuite pour les locataires et les propriétaires, par exemple en cas de désaccord sur la prise en charge du traitement.</li>
<li><strong>Information nationale</strong> : 0806 706 806 (prix d'un appel local) et <a href="https://stop-punaises.gouv.fr/" rel="noopener">stop-punaises.gouv.fr</a>.</li>
<li><strong>Votre médecin ou votre pharmacien</strong> si les piqûres provoquent une forte réaction ou une gêne importante.</li>
</ul>
<h2>Combien coûte un traitement à Aucamville ?</h2>
<p>Aucune source publique ne donne de tarif propre à Aucamville : les fourchettes observées pour l'agglomération toulousaine servent de repère, et certaines entreprises ajoutent des frais de déplacement. Le prix dépend surtout de la surface, du nombre de pièces touchées, du degré d'infestation et de la méthode (chaleur, vapeur, cryogénie, produits biocides, souvent combinés). Un appartement d'une ou deux pièces coûte en général moins cher qu'une maison avec plusieurs chambres. Nos fourchettes de prix, sourcées et mises à jour, sont dans le guide <a href="/prix-traitement-punaises-de-lit-toulouse.html">prix d'un traitement contre les punaises de lit à Toulouse</a>.</p>
<h2>Bien choisir l'entreprise</h2>
<ul>
<li>Exigez le <strong>certificat Certibiocide</strong> si l'entreprise utilise des produits biocides.</li>
<li>Demandez un <strong>diagnostic avant devis</strong> et un devis écrit détaillé : méthode, nombre de passages, délai entre les passages, frais de déplacement, garantie éventuelle.</li>
<li>Méfiez-vous des démarchages à domicile ou par téléphone, des prix annoncés sans visite et des demandes de paiement intégral avant intervention.</li>
</ul>
<p class="note">Sources consultées le 31 décembre 2026 : Insee, populations de référence 2023 (population municipale 2023 et 2017) ; Insee, recensement 2023 (type de logement, statut d'occupation, âge médian, structure par âge, données reprises par villesavivre.fr) ; base Banatic du ministère de l'Intérieur (rattachement à Toulouse Métropole, coordonnées de la mairie) ; Toulouse Métropole, pages « Commune d'Aucamville » (superficie, encombrants), « Les déchèteries », « Déchèterie de Saint-Alban », « Contacter Toulouse Métropole Interventions » et affiche « Que faire de mon objet encombrant ? » ; Ville d'Aucamville, pages « Collecte des déchets » et « Collecte des encombrants » ; stop-punaises.gouv.fr ; loi n° 89-462 du 6 juillet 1989, article 6. Tada House est un service de mise en relation, sans lien avec la mairie d'Aucamville ni Toulouse Métropole.</p>""",
faq=[("Qui contacter à Aucamville en cas de punaises de lit ?","Pour le traitement, une entreprise de désinsectisation certifiée. Si vous êtes locataire, prévenez votre bailleur par écrit ; en immeuble, prévenez aussi le syndic. Pour vos droits, l'ADIL de la Haute-Garonne (05 61 22 46 22) informe gratuitement. La mairie (05 62 75 94 94) peut vous orienter."),
("Comment jeter un matelas infesté à Aucamville ?","Emballez-le dans un film plastique fermé et rendez-le inutilisable. Apportez-le à la déchèterie de Saint-Alban, 2 impasse Jean Rouquette, avec votre Pass déchèterie gratuit. Sans véhicule, prenez rendez-vous pour la collecte des encombrants sur le site de Toulouse Métropole ou au 0800 201 440, en précisant qu'il s'agit d'un matelas emballé. Ne le laissez jamais sur le trottoir sans rendez-vous."),
("Y a-t-il une déchèterie à Aucamville ?","Non, la liste des déchèteries grand public de Toulouse Métropole n'en compte pas sur la commune. La plus proche est celle de Saint-Alban, impasse Jean Rouquette, accessible avec le Pass déchèterie de Decoset, valable dans toutes les déchèteries de la métropole.")],
date='2026-12-31')

print('ok')
