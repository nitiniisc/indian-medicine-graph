"""Write data/ingredients.csv: what each common ingredient is for.

Usage: python3 scripts/build_ingredients.py data   (run build_brands.py first)
"""
import csv,sys
T='''Pain and fever reliever|Paracetamol,Aceclofenac,Diclofenac,Nimesulide,Ibuprofen,Mefenamic Acid,Etoricoxib,Lornoxicam,Piroxicam,Ketorolac,Naproxen,Etodolac,Diclofenac diethylamine
Strong (opioid) painkiller|Tramadol,Tapentadol
Muscle relaxant|Thiocolchicoside,Chlorzoxazone,Tizanidine,Baclofen,Tolperisone
Swelling-reducing enzyme|Serratiopeptidase,Trypsin,Bromelain,Trypsin Chymotrypsin
Antibiotic (penicillin type)|Amoxycillin,Ampicillin,Cloxacillin,Dicloxacillin,Piperacillin
Protects an antibiotic from resistant bacteria|Clavulanic Acid,Sulbactam,Tazobactum
Antibiotic (cephalosporin type)|Cefixime,Ceftriaxone,Cefpodoxime Proxetil,Cefuroxime,Cefoperazone,Cefalexin,Cefadroxil,Ceftazidime,Cefotaxime,Cefepime
Antibiotic (macrolide type)|Azithromycin,Roxithromycin,Clarithromycin,Erythromycin
Antibiotic (quinolone type)|Ofloxacin,Levofloxacin,Ciprofloxacin,Norfloxacin,Moxifloxacin,Gatifloxacin
Antibiotic|Linezolid,Doxycycline,Clindamycin,Amikacin,Gentamicin,Meropenem,Nitrofurantoin,Rifaximin,Faropenem,Tobramycin,Neomycin,Mupirocin,Fusidic Acid,Vancomycin
Treats bacterial and parasite gut infections|Ornidazole,Metronidazole,Tinidazole,Nitazoxanide
Tuberculosis medicine|Isoniazid,Rifampicin,Pyrazinamide,Ethambutol
Antifungal|Itraconazole,Fluconazole,Terbinafine,Luliconazole,Ketoconazole,Clotrimazole,Miconazole
Worm and parasite medicine|Albendazole,Ivermectin,Permethrin
Malaria medicine|Artesunate,Artemether,Lumefantrine,Quinine,Chloroquine,Alpha-Beta Arteether
Reduces stomach acid (PPI)|Pantoprazole,Rabeprazole,Omeprazole,Esomeprazole,Lansoprazole
Reduces stomach acid (H2 blocker)|Ranitidine,Famotidine
Nausea and stomach-emptying medicine|Domperidone,Levosulpiride,Itopride,Ondansetron
Stomach lining protector or antacid|Sucralfate,Magaldrate,Aluminium Hydroxide,Oxetacaine
Relieves gas|Simethicone
Relieves cramps|Dicyclomine,Drotaverine
Constipation medicine|Lactulose,Sodium Picosulfate
Diarrhoea medicine|Racecadotril,Loperamide
Type 2 diabetes medicine (biguanide)|Metformin
Type 2 diabetes medicine (sulfonylurea)|Glimepiride,Gliclazide,Glibenclamide,Glipizide
Type 2 diabetes medicine (gliptin)|Teneligliptin,Vildagliptin,Sitagliptin,Linagliptin
Type 2 diabetes medicine (SGLT2 type)|Dapagliflozin,Empagliflozin
Type 2 diabetes medicine|Voglibose,Pioglitazone,Repaglinide
Blood pressure medicine (sartan)|Telmisartan,Losartan,Olmesartan Medoxomil,Azilsartan medoxomil,Valsartan
Blood pressure medicine (calcium channel blocker)|Amlodipine,Cilnidipine,Benidipine,Nifedipine,Diltiazem
Blood pressure and heart medicine (beta blocker)|Metoprolol Succinate,Atenolol,Propranolol,Nebivolol,Carvedilol,Bisoprolol
Blood pressure medicine (ACE inhibitor)|Ramipril,Enalapril,Lisinopril
Water tablet (diuretic)|Hydrochlorothiazide,Chlorthalidone,Torasemide,Spironolactone,Furosemide
Lowers cholesterol (statin)|Atorvastatin,Rosuvastatin
Lowers cholesterol or triglycerides|Fenofibrate,Ezetimibe
Prevents blood clots|Clopidogrel,Aspirin,Rivaroxaban,Warfarin,Apixaban,Enoxaparin
Reduces bleeding|Tranexamic Acid,Ethamsylate
Heart medicine|Digoxin,Nitroglycerin,Isosorbide Mononitrate,Nicorandil
Allergy medicine (antihistamine)|Levocetirizine,Cetirizine,Fexofenadine,Chlorpheniramine Maleate,Bilastine,Loratadine,Desloratadine,Hydroxyzine,Diphenhydramine
Allergy and asthma preventer|Montelukast
Opens the airways|Levosalbutamol,Salbutamol,Formoterol,Terbutaline,Doxofylline,Acebrophylline,Theophylline
Loosens mucus|Ambroxol,Bromhexine,Guaifenesin,Acetylcysteine
Cough suppressant|Dextromethorphan Hydrobromide,Codeine
Relieves a blocked nose|Phenylephrine,Xylometazoline,Pseudoephedrine
Steroid (reduces inflammation)|Deflazacort,Methylprednisolone,Prednisolone,Dexamethasone,Betamethasone,Budesonide,Hydrocortisone,Beclometasone,Mometasone,Clobetasol,Fluticasone Propionate
Thyroid hormone|Thyroxine
Gout medicine|Febuxostat,Allopurinol
Nerve pain or epilepsy medicine|Pregabalin,Gabapentin
Epilepsy medicine|Levetiracetam,Phenytoin,Carbamazepine,Oxcarbazepine,Lamotrigine,Sodium Valproate,Valproic Acid,Divalproex,Topiramate,Clobazam
Depression and anxiety medicine|Escitalopram Oxalate,Sertraline,Fluoxetine,Paroxetine,Duloxetine,Amitriptyline,Nortriptyline,Mirtazapine
Calming or sleep medicine|Clonazepam,Alprazolam,Lorazepam,Diazepam,Etizolam,Zolpidem,Chlordiazepoxide
Mental health medicine (antipsychotic)|Olanzapine,Risperidone,Quetiapine,Aripiprazole,Amisulpride,Haloperidol
Vertigo medicine|Betahistine,Cinnarizine
Prostate medicine|Tamsulosin,Dutasteride,Silodosin,Finasteride
Erectile dysfunction medicine|Sildenafil,Tadalafil
Vitamin or supplement|Methylcobalamin,Folic Acid,Vitamin D3,Niacinamide,Vitamin B6 (Pyridoxine)
Antiviral|Acyclovir,Valacyclovir
Liver and gallstone medicine|Ursodeoxycholic Acid,Silymarin
Transplant and immune medicine|Tacrolimus,Ciclosporin
Hormone (progesterone type)|Progesterone,Progesterone (Natural Micronized),Norethisterone
Mood stabiliser|Lithium carbonate'''
N=set('Thyroxine,Warfarin,Phenytoin,Carbamazepine,Digoxin,Tacrolimus,Ciclosporin,Lithium,Lithium carbonate,Theophylline,Sodium Valproate,Valproic Acid,Divalproex,Levetiracetam,Lamotrigine,Oxcarbazepine,Topiramate,Clobazam'.split(','))
have=set()
for k in csv.reader(open(sys.argv[1]+'/formulas.csv')):
    for p in k[0].split(' + '): have.add(p.rsplit(' (',1)[0])
with open(sys.argv[1]+'/ingredients.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(['ingredient','use','careful'])
    for l in T.split('\n'):
        u,n=l.split('|')
        for i in n.split(','):
            if i in have:w.writerow([i,u,1 if i in N else ''])
            else:print('missing',i)
