# -*- coding: utf-8 -*-
"""Guías para extranjeros (inglés). Las genera guias.py.

Intención de búsqueda propia de cada una (agente seo): no repiten la página de cada cirugía
ni las de costo/seguros; responden lo que pregunta quien vive o vacaciona en Vallarta y no
conoce el sistema de salud de aquí. COFEPRIS: sin superlativos ni promesas.
Hechos de la práctica usados (todos confirmados por el Dr.): consulta $800 MXN; honorarios de
vesícula desde $30,000 MXN (cirujano, ayudante, anestesiólogo, instrumentista y consultas de
control; No incluye: hospital ni valoración); vigencia 31-mar-2027; trabaja con todas las
aseguradoras nacionales e internacionales y se ajusta al tabulador de cada una; hace el informe
médico; urgencias a cualquier hora 33 3971 8620; consulta en Healthcare by the Sea.
"""

PAGINAS = [
# ───────────────────────────── HUB ─────────────────────────────
dict(
    clave="guia",
    carpeta="surgery-in-vallarta",
    par="/cirugia-en-vallarta/",
    title="Surgery in Vallarta: a guide for expats and visitors | Dr. Jason Valdivia",
    desc="How surgery works in Puerto Vallarta if you live here or are visiting: finding a surgeon, the consultation, hospitals, insurance, costs, language and follow-up.",
    h1="Surgery in Vallarta: a guide for expats and visitors",
    lede="If you live in Puerto Vallarta, spend the winter here or are on vacation, needing surgery raises questions that have nothing to do with medicine: how the system works, who pays the hospital, whether your insurance applies, and whether you will be understood. This guide answers those questions, step by step.",
    secciones=[
        ("How private surgery works in Mexico",
         ["<p>In private practice in Mexico, the surgeon and the hospital charge separately. The surgeon's fees cover the surgical team; the hospital bills for the operating room, supplies, medications and the stay. Before scheduling, you should receive both in writing.</p>",
          "<p>Most general surgery is done in private hospitals or outpatient surgical centers, and many procedures are same-day: you go home a few hours after surgery.</p>"]),
        ("Step 1: the consultation",
         ["<p>Everything starts with an in-person consultation. I review your symptoms and any studies you bring, examine you and, when needed, order an ultrasound or blood tests. You leave knowing whether you need surgery, how it would be done and what it would cost.</p>",
          "<ul><li><b>Cost:</b> $800 MXN.</li><li><b>Where:</b> Healthcare by the Sea, De Los Tules 168-10, Jardines de Las Gaviotas, Puerto Vallarta.</li><li><b>Language:</b> the whole consultation can be in English.</li><li><b>Bring:</b> previous studies (even from home), your medication list and your insurance policy if you have one.</li></ul>"]),
        ("Step 2: the written estimate",
         ["<p>If surgery is recommended, you receive my fees in writing and the hospital's quote. My fees include the surgeon, the first assistant, the anesthesiologist, the scrub nurse and the follow-up visits after surgery. Not included: the hospital (operating room, supplies and stay) and the initial consultation.</p>",
          "<p>You can see starting fees for each procedure on the <a href=\"/surgery-cost-puerto-vallarta/\">surgery cost page</a>.</p>"]),
        ("Step 3: insurance",
         ["<p>I work with all national and international insurers and adjust to each one's fee schedule. In the consultation I prepare the medical report your insurer asks for. Whether your plan pays the hospital directly or reimburses you afterwards depends on your policy, so call your insurer before surgery.</p>",
          "<p>More detail in <a href=\"/surgery-with-us-canadian-insurance-puerto-vallarta/\">Using US or Canadian insurance for surgery in Puerto Vallarta</a>.</p>"]),
        ("Step 4: surgery and recovery",
         ["<p>Each procedure has its own step-by-step page: what happens before, on the day of surgery, in the operating room and during the first week at home. For example, <a href=\"/gallbladder-surgery/step-by-step/\">how gallbladder surgery works</a> or <a href=\"/hernia-surgery-puerto-vallarta/step-by-step/\">how hernia surgery works</a>.</p>",
          "<p>Follow-up visits are part of the fees. If you plan to travel home, we set the timing at the follow-up visit, according to how you are recovering, and you leave with a written report for your doctor at home.</p>"]),
        ("If it is an emergency",
         ["<p>Severe abdominal pain, a hernia that will not go back in, or fever with abdominal pain do not wait for a consultation. Go to the nearest emergency room and ask for the general surgery consult. Surgical emergencies, at any hour: <a href=\"tel:+523339718620\">33 3971 8620</a>.</p>",
          "<p>What happens next is explained in <a href=\"/emergency-surgery-on-vacation-puerto-vallarta/\">Emergency surgery on vacation in Puerto Vallarta</a>.</p>"]),
    ],
    faq=[("Do I need a referral from my doctor?", "No. You can book the consultation directly by WhatsApp. If your doctor at home has notes or studies, bring them: they help."),
         ("Will I be able to communicate in English?", "Yes. The consultation, the written estimate and the instructions can be in English."),
         ("Can I get my medical records in English?", "Yes. I can give you a written medical report in English for your doctor or your insurer at home."),
         ("How do I know what the total will be?", "The total depends on the procedure and the hospital. You receive my fees and the hospital's quote in writing before deciding.")],
    relacionadas=["seguro", "vacaciones", "vesicula"],
),

# ───────────────────────────── SEGURO ─────────────────────────────
dict(
    clave="seguro",
    carpeta="surgery-with-us-canadian-insurance-puerto-vallarta",
    par="/cirugia-con-seguro-extranjero/",
    title="Using US or Canadian insurance for surgery in Puerto Vallarta | Dr. Valdivia",
    desc="How health insurance from the United States or Canada works for surgery in Puerto Vallarta: Medicare, provincial plans, travel and international insurance, and paperwork.",
    h1="Using US or Canadian insurance for surgery in Puerto Vallarta",
    lede="I work with all national and international insurers and adjust to each one's fee schedule. What changes from one patient to another is the policy: what it covers abroad, whether it pays the hospital directly or reimburses you, and what paperwork it asks for. This page explains what to check, by type of coverage.",
    secciones=[
        ("Before anything else: call your insurer",
         ["<p>The answer that matters is in your policy, not in a general rule. Before scheduling, ask your insurer these questions:</p>",
          "<ul><li>Does my plan cover surgery in Mexico, and is it only for emergencies or also for scheduled surgery?</li><li>Do you pay the hospital directly, or do I pay and you reimburse me?</li><li>Do you need pre-authorization, and what documents do you need from the surgeon?</li><li>Is there a deductible, a copay or a limit for care abroad?</li></ul>"]),
        ("Medicare",
         ["<p>In general, Original Medicare does not cover care received outside the United States, apart from a few narrow exceptions. Some Medicare Advantage and supplemental (Medigap) plans include emergency coverage abroad. Check your plan's foreign travel benefit before counting on it.</p>"]),
        ("Canadian provincial health plans",
         ["<p>Provincial plans usually pay only part of emergency care received outside Canada, at their own rates, and generally do not cover scheduled surgery abroad. That is why most Canadians in Vallarta carry travel or international medical insurance. Check with your province and your insurer.</p>"]),
        ("Travel insurance",
         ["<p>Travel insurance is designed for emergencies: appendicitis, an inflamed gallbladder, a hernia that gets stuck. Many policies ask you to call their assistance line <b>before</b> or as soon as possible after going to the hospital. Keep that number with your passport.</p>",
          "<p>Scheduled surgery for a problem you already knew about is usually excluded. Ask before planning it.</p>"]),
        ("International health insurance and Mexican policies",
         ["<p>International plans (for people who live abroad) and Mexican major medical policies usually cover scheduled surgery, with pre-authorization. I adjust to the insurer's fee schedule and prepare the medical report it requests.</p>"]),
        ("What I give you for your insurer",
         ["<ul><li>A medical report with the diagnosis and the planned procedure.</li><li>The written estimate of my fees.</li><li>After surgery, the operative report and the pathology result when it applies.</li></ul>",
          "<p>The hospital gives you its own invoice and documents for the hospital part.</p>"]),
        ("If you pay out of pocket",
         ["<p>Many patients pay directly and then file a claim with their insurer. You receive my fees and the hospital's quote in writing before surgery. Starting fees are on the <a href=\"/surgery-cost-puerto-vallarta/\">surgery cost page</a>.</p>"]),
    ],
    faq=[("Do you work with my insurer?", "I work with all national and international insurers and adjust to each one's fee schedule. Bring your policy details to the consultation."),
         ("Do you bill my insurer directly?", "It depends on your insurer and your policy. Some pay directly after pre-authorization; others reimburse you. Ask your insurer which applies to you."),
         ("What documents will my insurer need?", "Usually a medical report, the estimate and, after surgery, the operative report and invoices. I prepare the medical documents; the hospital provides its own."),
         ("Does Medicare pay for surgery in Mexico?", "In general, Original Medicare does not cover care outside the United States. Some Medicare Advantage or supplemental plans include emergency coverage abroad. Check your plan.")],
    relacionadas=["guia", "vacaciones", "vesicula"],
),

# ───────────────────────────── VACACIONES ─────────────────────────────
dict(
    clave="vacaciones",
    carpeta="emergency-surgery-on-vacation-puerto-vallarta",
    par="/cirugia-de-urgencia-en-vacaciones/",
    title="Emergency surgery on vacation in Puerto Vallarta | Dr. Jason Valdivia",
    desc="What to do if you need emergency surgery while on vacation in Puerto Vallarta: warning signs, where to go, travel insurance, the hospital stay and flying home.",
    h1="Emergency surgery on vacation in Puerto Vallarta",
    lede="Appendicitis, an inflamed gallbladder or a hernia that gets stuck do not check your travel dates. If it happens in Puerto Vallarta, this is what to do, in order: recognize the warning signs, get to an emergency room, call your insurer, and plan your recovery and your flight home.",
    secciones=[
        ("Signs that should not wait",
         ["<ul><li>Abdominal pain that gets worse over hours, especially if it started around the belly button and moved to the lower right side.</li><li>Pain under the right ribs for several hours, with nausea, vomiting or fever.</li><li>A hernia that becomes hard, painful or changes color and will not go back in.</li><li>A hard, rigid belly, vomiting that does not stop, or not passing gas.</li></ul>",
          "<p>Do not wait for the next day or for a message to be answered. Do not eat or drink anything, in case surgery is needed.</p>"]),
        ("Where to go",
         ["<p>Go to the emergency room of the nearest private hospital, or the one your travel insurance tells you to use. Ask for the general surgery consult. If you cannot get there, call 911.</p>",
          "<p>Surgical emergencies, at any hour: <a href=\"tel:+523339718620\">33 3971 8620</a>. Call, do not text: a message may not be read right away.</p>"]),
        ("Call your travel insurance",
         ["<p>Many travel policies ask you to call their assistance line before going to the hospital or as soon as possible afterwards. They may direct you to a hospital or arrange payment. Keep your policy number and that phone number with your passport.</p>",
          "<p>I prepare the medical report your insurer asks for. More in <a href=\"/surgery-with-us-canadian-insurance-puerto-vallarta/\">Using US or Canadian insurance for surgery in Puerto Vallarta</a>.</p>"]),
        ("In the emergency room",
         ["<p>The first hours answer one question: does this need surgery today? Blood tests, an ultrasound or a CT scan, and an exam by the surgeon. If surgery is needed, I explain it, with its risks and alternatives, in English, before you sign. Laparoscopy is used when conditions allow it.</p>",
          "<p>The full sequence is in <a href=\"/emergency-surgery-puerto-vallarta/step-by-step/\">emergency surgery, step by step</a>.</p>"]),
        ("Your vacation after surgery",
         ["<p>Plan for the incisions, not for the beach: no pool, ocean or hot tub until they have closed, and no heavy luggage for the first weeks. Walking is part of the treatment. Pain is controlled with medication and decreases day by day.</p>"]),
        ("Flying home",
         ["<p>When you can fly depends on the surgery and on how you recover, so we set it at the follow-up visit rather than on day one. Before you leave you receive a written report in English for your doctor at home, with what was done and what to watch for.</p>",
          "<p>If your return date is close, tell me at the start: it helps plan the follow-up.</p>"]),
    ],
    faq=[("Can I see you if I am staying in Nuevo Vallarta or Bucerías?", "Yes. Emergency surgery is done in a hospital, and many patients come from Nuevo Vallarta, Bucerías and Riviera Nayarit. Go to the nearest emergency room and ask for the general surgery consult."),
         ("Will my travel insurance pay?", "It depends on your policy. Call the assistance line on your card as soon as you can: they tell you what is covered and how payment works."),
         ("Can I change my flight because of the surgery?", "Many airlines and travel policies accept a medical note to change a flight. I can give you one with the dates."),
         ("Do I need to stay near the hospital after surgery?", "For the first days it is better to stay within reach of the hospital and keep the follow-up visit. After that, it depends on how you recover.")],
    relacionadas=["guia", "seguro", "vesicula"],
),

# ───────────────────────────── VESÍCULA EN MÉXICO ─────────────────────────────
dict(
    clave="vesicula",
    carpeta="gallbladder-surgery-mexico",
    par="/cirugia-de-vesicula-en-mexico/",
    title="Gallbladder surgery in Mexico: what to know before you decide | Dr. Valdivia",
    desc="Planning gallbladder surgery in Mexico? What a fair estimate includes, the questions to ask a surgeon, how long to plan for, and how follow-up works if you live abroad.",
    h1="Gallbladder surgery in Mexico: what to know before you decide",
    lede="Many people from the United States and Canada consider having their gallbladder removed in Mexico, and many who live in Puerto Vallarta simply need it done here. Price matters, but it is not the only thing to compare. This page explains what to ask, what a complete estimate includes, and how to plan the time.",
    secciones=[
        ("Compare complete estimates, not headline prices",
         ["<p>A low advertised price can leave things out. A complete estimate separates two parts:</p>",
          "<ul><li><b>The surgical team's fees:</b> surgeon, first assistant, anesthesiologist and scrub nurse, and whether follow-up visits are included.</li><li><b>The hospital:</b> operating room, supplies, medications and the stay, which change between hospitals.</li></ul>",
          "<p>In my practice, fees for laparoscopic gallbladder surgery start at $30,000 MXN and include the surgical team and the follow-up visits. Not included: the hospital and the consultation ($800 MXN). You receive both parts in writing before scheduling. Prices valid until March 31, 2027.</p>"]),
        ("Questions to ask any surgeon",
         ["<ul><li>Is the surgeon certified in general surgery, and can you see the professional license (cédula)?</li><li>Will the operation be laparoscopic, and what happens if it has to be converted to open surgery?</li><li>Who is on the team, and who sees you after surgery?</li><li>What exactly does the estimate include, in writing?</li><li>Who do you call if something comes up after you go home?</li></ul>",
          "<p>My credentials and license numbers are on the <a href=\"/credentials-puerto-vallarta/\">credentials page</a>.</p>"]),
        ("How long to plan for",
         ["<p>The consultation and studies come first: an ultrasound and blood tests, which you can also bring from home. The surgery takes 45 to 90 minutes and most people go home the same day. Follow-up visits come after.</p>",
          "<p>If you are traveling for surgery, plan the consultation, the surgery and the first follow-up within your stay, and do not book the return flight for the day after. What happens each day is described in <a href=\"/gallbladder-surgery/step-by-step/\">how gallbladder surgery works, step by step</a>.</p>"]),
        ("Your records for your doctor at home",
         ["<p>You leave with a written report in English: diagnosis, what was done, the pathology result when it is ready, and what to watch for. That way your doctor at home has the full picture.</p>"]),
        ("Insurance",
         ["<p>I work with all national and international insurers and adjust to each one's fee schedule. Many scheduled surgeries abroad are not covered by travel insurance, so check your policy first. More in <a href=\"/surgery-with-us-canadian-insurance-puerto-vallarta/\">Using US or Canadian insurance for surgery in Puerto Vallarta</a>.</p>"]),
    ],
    faq=[("How much does gallbladder surgery cost in Puerto Vallarta?", "My fees start at $30,000 MXN and include the surgical team and follow-up visits. Not included: the hospital, which varies by hospital and room, and the $800 MXN consultation. You receive both in writing before scheduling."),
         ("Can I bring my ultrasound from home?", "Yes. Bring the images or the report. If they are recent and clear, they may be enough to plan the surgery."),
         ("Is laparoscopic surgery done in Mexico the same as at home?", "Laparoscopic cholecystectomy is the standard operation for gallstones in Mexico, as in the United States and Canada. What you should compare is the surgeon's training, the hospital and what the estimate includes."),
         ("Who takes care of me if I have a problem after I fly home?", "Before you leave you receive a written report for your doctor at home, and you can contact me by WhatsApp. For an emergency at home, go to your local emergency department.")],
    relacionadas=["guia", "seguro", "vacaciones"],
),
]
