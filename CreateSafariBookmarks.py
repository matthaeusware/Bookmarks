from html import escape


# ============================================================
# SAFARI BOOKMARK GENERATOR
# ============================================================
#
# Creates a Safari-compatible Netscape Bookmark HTML file.
#
# IMPORTANT:
# Every URL is included EXACTLY ONCE.
#
# Generated file:
#     Safari_Residency_Bookmarks.html
# ============================================================


OUTPUT_FILE = "Safari_Residency_Bookmarks.html"


# ============================================================
# HTML HELPERS
# ============================================================

def bookmark(title, url):
    return (
        f'        <DT><A HREF="{escape(url, quote=True)}">'
        f'{escape(title)}</A>\n'
    )


def folder(title, items):
    html = f"    <DT><H3>{escape(title)}</H3>\n"
    html += "    <DL><p>\n"

    for item in items:

        item_type, value = item

        if item_type == "bookmark":
            html += bookmark(value[0], value[1])

        elif item_type == "folder":
            html += folder(value[0], value[1])

    html += "    </DL><p>\n"

    return html


# ============================================================
# BOOKMARK STRUCTURE
# ============================================================

bookmarks = [

    # ========================================================
    # BOOKMARKS MENU
    # ========================================================

    (
        "folder",
        (
            "Bookmarks Menu",
            [

                (
                    "folder",
                    (
                        "Favorites",
                        [

                            (
                                "folder",
                                (
                                    "Residency",
                                    [

                                        (
                                            "folder",
                                            (
                                                "Resources",
                                                [


                                                    # ====================================================
                                                    # RESOURCES > RESOURCES
                                                    # ====================================================

                                                    (
                                                        "folder",
                                                        (
                                                            "Resources",
                                                            [

                                                                ("bookmark", (
                                                                    "OE",
                                                                    "https://www.openevidence.com/"
                                                                )),

                                                                ("bookmark", (
                                                                    "CPS NLM",
                                                                    "https://notebooklm.google.com/notebook/d1dca16a-ee44-43ff-83f2-3f7d2a573076"
                                                                )),

                                                                ("bookmark", (
                                                                    "SickKids P & P",
                                                                    "https://q8vn3kr7xl2mz9pt5wh4cj6smw.onrender.com/website"
                                                                )),

                                                                ("bookmark", (
                                                                    "Sketchy",
                                                                    "https://www.sketchy.com/"
                                                                )),

                                                                ("bookmark", (
                                                                    "DoctorDle",
                                                                    "https://doctordle.org/"
                                                                )),

                                                                ("bookmark", (
                                                                    "PsychDB",
                                                                    "https://www.psychdb.com/home"
                                                                )),

                                                                ("bookmark", (
                                                                    "PGME Resources",
                                                                    "https://drive.google.com/file/d/1dFgjJC75eUrQPGXoi_PwQSh760xNrkei/view?usp=share_link"
                                                                )),

                                                                ("bookmark", (
                                                                    "PGME",
                                                                    "https://conniehzli.notion.site/PGME-e29c42dea23c4c65b9475b27a714acd1?pvs=73"
                                                                )),

                                                                ("bookmark", (
                                                                    "UGME",
                                                                    "https://conniehzli.notion.site/UGME-0f8bacb701cf45b181376c22105a993a?pvs=73"
                                                                )),

                                                                ("bookmark", (
                                                                    "Hematology Notes",
                                                                    "https://conniehzli.notion.site/Hematology-a07678fbd3084be78ad4dc0aeacb249a"
                                                                )),

                                                                ("bookmark", (
                                                                    "OCC Education",
                                                                    "https://occeducation.notion.site/Presentations-Handouts-Algorithms-b96d54088ee345069b6d8929a7976285"
                                                                )),

                                                                ("bookmark", (
                                                                    "Clinical Problem Solving",
                                                                    "https://clinicalproblemsolving.com/"
                                                                )),

                                                                ("bookmark", (
                                                                    "UGME",
                                                                    "https://conniehzli.notion.site/UGME-0f8bacb701cf45b181376c22105a993a"
                                                                )),

                                                                ("bookmark", (
                                                                    "PGME",
                                                                    "https://conniehzli.notion.site/PGME-e29c42dea23c4c65b9475b27a714acd1"
                                                                )),

                                                                ("bookmark", (
                                                                    "UpToDate",
                                                                    "https://www-uptodate-com.myaccess.library.utoronto.ca/contents/search"
                                                                )),

                                                                ("bookmark", (
                                                                    "Lexicomp",
                                                                    "https://www.wolterskluwer.com/en/solutions/lexicomp"
                                                                )),

                                                                ("bookmark", (
                                                                    "AMBOSS Videos",
                                                                    "https://www.youtube.com/@ambossmedical"
                                                                )),

                                                                ("bookmark", (
                                                                    "Virtual Physical Exam",
                                                                    "https://medicine.stanford.edu/news/current-news/standard-news/virtual-physical-exam.html"
                                                                )),

                                                                ("bookmark", (
                                                                    "Virtual Physical Exam (Video)",
                                                                    "https://www.youtube.com/watch?v=4hRObfNyDvc"
                                                                )),

                                                                ("bookmark", (
                                                                    "The Hub",
                                                                    "http://thehub.utoronto.ca/clinicalskills/"
                                                                )),

                                                                ("bookmark", (
                                                                    "Textbooks",
                                                                    "https://onedrive.live.com/?authkey=%21AoF_rBdtfYRCF8I&id=A1979505C529B27C%21176&cid=A1979505C529B27C"
                                                                )),

                                                                ("bookmark", (
                                                                    "JLim Notes",
                                                                    "https://drive.google.com/drive/folders/1APNLUCTrNj5GQLHhiUGGDx5UoPSYaOYn"
                                                                )),

                                                                ("bookmark", (
                                                                    "2T6 Resource Hub",
                                                                    "https://drive.google.com/drive/u/0/folders/1KotsAoOCLe3ozGTJY4l2nOpqr60keriK"
                                                                )),

                                                                ("bookmark", (
                                                                    "Anki C3",
                                                                    "https://drive.google.com/drive/folders/1FrNBpS_9pOTqxzBq-dTw-gAU-bZd9Dfq"
                                                                )),

                                                                ("bookmark", (
                                                                    "OnlineMedEd",
                                                                    "https://www.onlinemeded.com/"
                                                                )),

                                                            ]
                                                        )
                                                    ),


                                                    # ====================================================
                                                    # RESOURCES > PAEDS
                                                    # ====================================================

                                                    (
                                                        "folder",
                                                        (
                                                            "Paeds",
                                                            [

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "General",
                                                                        [

                                                                            ("bookmark", (
                                                                                "CPS Statements",
                                                                                "https://cps.ca/en/documents"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Paeds In Review",
                                                                                "https://publications.aap.org/pediatricsinreview?autologincheck=redirected"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Paeds UBC Hub",
                                                                                "https://learn.pediatrics.ubc.ca/body-systems/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Paeds U of T Hub",
                                                                                "https://thehub.utoronto.ca/pediatrics/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Paeds Cin Hub",
                                                                                "https://www.cincinnatichildrens.org/professional/resources"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Paeds Cards",
                                                                                "https://cards.ucalgary.ca/collection"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Paeds Cases",
                                                                                "https://www.pedscases.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "PUPDOC",
                                                                                "https://www.pupdoc.ca/en/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Reset Pediatric Lifestyle Medicine",
                                                                                "https://www.resetpediatrics.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ECHO Ontario",
                                                                                "https://www.echoontario.ca/#1"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Ellen Yack and Associates Paediatric Therapy Services",
                                                                                "http://ellenyack.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Eye See Eye Learn Program Ontario Association of Optometrists",
                                                                                "https://optom.on.ca/esel/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Looksee Checklist by ndds",
                                                                                "https://www.lookseechecklist.com/Default"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "UBC Learn Paediatrics",
                                                                                "https://learn.pediatrics.ubc.ca/body-systems/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Rourke Baby Record",
                                                                                "https://www.rourkebabyrecord.ca/downloads.asp"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Development",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Growth Curve",
                                                                                "https://www.peditools.org/fenton2013/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "NS Dev Screen",
                                                                                "http://apps.machealth.ca/ndds/index.htm?ln=en"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Autism Screening",
                                                                                "https://www.autismspeaks.org/screen-your-child"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ADOS-2 Assessment",
                                                                                "https://www.wpspublish.com/ados-2-autism-diagnostic-observation-schedule-second-edition"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Autism Resources",
                                                                                "https://ctnsy.ca/autism"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ADHD Resources",
                                                                                "https://healthymindslearning.ca/rollingwith-adhd/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Transition Care",
                                                                                "https://www.gottransition.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CDI SNAP Program",
                                                                                "https://childdevelop.ca/snap/snap-programs"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "HANS Autism Physician Handbook",
                                                                                "https://autismalberta.ca/files/PhyHandbook_020416.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Triple P Parenting",
                                                                                "https://www.triplep-parenting.ca/ont-en/triple-p/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Neonatology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "NRP Textbook",
                                                                                "https://publications.aap.org/aapbooks/monograph/800/Textbook-of-Neonatal-ResuscitationR"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Toronto Neonatal Hub",
                                                                                "https://torontocentreforneonatalhealth.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "KP Sepsis Calculator",
                                                                                "https://neonatalsepsiscalculator.kaiserpermanente.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Newborn Nursery Stanford Medicine",
                                                                                "https://med.stanford.edu/newborns"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Newt Newborn Weight Loss Tool",
                                                                                "https://newbornweight.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Ontario MOH RSV Prevention Programs",
                                                                                "https://www.ontario.ca/page/respiratory-syncytial-virus-rsv-prevention-programs"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Emergency & Neurology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Febrile Seizures",
                                                                                "https://www.pedscases.com/sites/default/files/Febrile%20Seizures_0.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Epilepsy Diagnosis",
                                                                                "https://www.epilepsydiagnosis.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Diagnosis and management of sepsis in the paediatric patient",
                                                                                "https://cps.ca/en/documents/position/diagnosis-and-management-of-sepsis-in-the-paediatric-patient"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Management of well-appearing febrile young infants aged ≤90 days",
                                                                                "https://cps.ca/en/documents/position/management-of-well-appearing-febrile-young-infants-aged-90-days"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "TREKK Emergency Medicine Guidelines",
                                                                                "https://trekk.ca/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Genetics & Immunology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "GWS Ontario",
                                                                                "https://gsontario.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Immunodeficiency",
                                                                                "https://www.immunodeficiencysearch.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Down Syndrome Ontario",
                                                                                "https://www.dsontario.ca/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Rheumatology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Paeds GALS",
                                                                                "https://ped-rheum.biomedcentral.com/articles/10.1186/1546-0096-11-44"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Dermatology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Society of Paediatric Dermatology Patient Handouts",
                                                                                "https://pedsderm.net/for-patients-families/patient-handouts/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Respirology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Asthma Action Plan",
                                                                                "https://childhealthbc.ca/sites/default/files/asthma_fillable_action_plan_ages_6_-_18_october_2018.pdf"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Psychiatry",
                                                                        [

                                                                            ("bookmark", (
                                                                                "CADDAC ADHD",
                                                                                "https://caddac.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "RCADS Paediatric Anxiety and Depression",
                                                                                "https://www.corc.uk.net/outcome-experience-measures/revised-childrens-anxiety-and-depression-scale-rcads/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Nutrition & Feeding",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Baby's Best Chance: Parents' Handbook of Pregnancy and Baby Care",
                                                                                "https://www.healthlinkbc.ca/pregnancy-parenting/babys-best-chance"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Breastfeeding",
                                                                                "https://www.toronto.ca/wp-content/uploads/2017/11/8ed5-tph-breastfeeding-protocol-3-signs-effective-breastfeeding-2013.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Constipation in Babies",
                                                                                "https://www.albertahealthservices.ca/assets/info/nutrition/if-nfs-constipation-in-babies-and-children.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Ellyn Satter Division of Responsibility",
                                                                                "https://www.ellynsatterinstitute.org/wp-content/uploads/2015/08/ELLYN-SATTER%E2%80%99S-DIVISION-OF-RESPONSIBILITY-IN-FEEDING.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Iron Supplementation",
                                                                                "https://kidsnewtocanada.ca/conditions/iron"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Tongue Tie Release Stretches",
                                                                                "https://www.drghaheri.com/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Patients",
                                                                        [

                                                                            ("bookmark", (
                                                                                "AboutKidsHealth",
                                                                                "https://www.aboutkidshealth.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Caring for Kids",
                                                                                "https://caringforkids.cps.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Caring for Kids New to Canada",
                                                                                "https://kidsnewtocanada.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "No Family Doctor",
                                                                                "https://www.nygh.on.ca/areas-care/maternal-newborn-and-paediatric-care/if-you-dont-have-a-family-doctor/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Got Transition",
                                                                                "https://www.gottransition.org/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),

                                                            ]
                                                        )
                                                    ),


                                                    # ====================================================
                                                    # RESOURCES > CLINICAL
                                                    # ====================================================

                                                    (
                                                        "folder",
                                                        (
                                                            "Clinical",
                                                            [


                                                                # ============================================
                                                                # CARDIOLOGY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Cardiology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "ECG & Holter Training",
                                                                                "https://sickkidsca.sharepoint.com/sites/HeartStationTeamWorkspace/Shared%20Documents/Forms/AllItems.aspx?id=%2Fsites%2FHeartStationTeamWorkspace%2FShared%20Documents%2FECG%20and%20Holter%20training%20videos&p=true&ga=1"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ECG Simulator",
                                                                                "https://www.skillstat.com/tools/ecg-simulator/#/-home"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ECG QRS",
                                                                                "https://ecgwaves.com/ecg-qrs-complex-q-r-s-wave-duration-interval/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ECGpedia Cases",
                                                                                "https://en.ecgpedia.org/index.php?title=Cases_and_Examples"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ECG Cases",
                                                                                "https://ecg.bidmc.harvard.edu/maven/mavenmain.asp"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ECG Made Simple",
                                                                                "https://ecgmadesimple.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ECG Axis",
                                                                                "https://litfl.com/ecg-axis-interpretation/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "AVNRT",
                                                                                "https://www.osmosis.org/learn/Atrioventricular_nodal_reentrant_tachycardia_(AVNRT)"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ACLS Video",
                                                                                "https://www.youtube.com/watch?v=ZcDLzppD4Jc"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ECG Blog by Dr. Smith",
                                                                                "https://hqmeded-ecg.blogspot.com/p/teaching-images.html"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ECG Wave-Maven",
                                                                                "https://ecg.bidmc.harvard.edu/maven/mavenmain.asp"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "LITFL HOCM",
                                                                                "https://litfl.com/hypertrophic-cardiomyopathy-hcm-ecg-library/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "How to Read an ECG | ECG Interpretation | EKG | Geeky Medics",
                                                                                "https://geekymedics.com/how-to-read-an-ecg/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "12 Lead ECG - 3D model",
                                                                                "https://sketchfab.com/3d-models/12-lead-ecg-beb79750243841b8be64e2f59b4f64d0"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "How to interpret the ECG: A systematic approach – Cardiovascular Education",
                                                                                "https://ecgwaves.com/topic/systematic-clinical-ecg-interpretation-review-guide/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Pre-excitation syndromes – LITFL",
                                                                                "https://litfl.com/pre-excitation-syndromes-ecg-library/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CHA₂DS₂-VASc Score",
                                                                                "https://www.mdcalc.com/calc/801/cha2ds2-vasc-score-atrial-fibrillation-stroke-risk#when-to-use"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # ADDICTION MEDICINE
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Addiction Medicine",
                                                                        [

                                                                            ("bookmark", (
                                                                                "CAMH Smoking Cessation: Overview of Nicotine Replacement Therapy",
                                                                                "https://www.camh.ca/en/professionals/treating-conditions-and-disorders/smoking-cessation/smoking-cessation---treatment/smoking-cessation---overview-of-nicotine-replacement-therapy"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Canadian Centre on Substance Use and Addiction",
                                                                                "https://www.ccsa.ca/canadas-guidance-alcohol-and-health"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Safer Opioid Prescribing",
                                                                                "https://www.cpd.utoronto.ca/opioidprescribing/wp-content/plugins/safe-opioids-infographic//files/navigating-opioids-web.pdf"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # ALLERGY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Allergy",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Allergy Aware",
                                                                                "https://www.allergyaware.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "AllergyCheck",
                                                                                "https://allergycheck.ca/#/Home"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Anaphylaxis Emergency Plan",
                                                                                "https://allergiesalimentairescanada.org/tools-and-downloads/downloads/emergency-plan-forms/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "HLA Testing Request Lifelabs",
                                                                                "https://www.uhn.ca/Labs/Programs_Departments/HLA/Documents/UHN_HLA_Lab_Requisition_for_Typing_LifeLabs.pdf"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # ANATOMY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Anatomy",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Anatomymapper",
                                                                                "https://anatomymapper.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Ken Hub",
                                                                                "https://www.kenhub.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "McMaster",
                                                                                "https://macanatomy.mcmaster.ca/not-logged-in/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "TeachMeAnatomy",
                                                                                "https://teachmeanatomy.info/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "UofT",
                                                                                "http://emodules.med.utoronto.ca/Anatomy/Lab20/story.html"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "BlueLink",
                                                                                "http://www.med.umich.edu/lrc/coursepages/m1/anatomy2010/html/modules/intro_autonomics_1_module/autonomics_04.html"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # ANAESTHESIA
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Anaesthesia",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Drive",
                                                                                "https://drive.google.com/drive/folders/1tWYdLHjmxWmGQ0C55l3DmXR0hHukigjg"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Textbooks",
                                                                                "http://www.virtual-anaesthesia-textbook.com/index.shtml"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "IV, ventilation, intubation",
                                                                                "http://www.nejm.org/multimedia/medical-videos"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "IARS Wiki",
                                                                                "http://www.openanesthesia.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Elentra Resources",
                                                                                "https://meded.utoronto.ca/medicine/community/ans310y_83_86_98_104_109_113_120:resources"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Drugs in OR Module",
                                                                                "https://sites.google.com/view/anesthesia-clerkship/module-overview?authuser=0"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "AnesthesiologyQR",
                                                                                "https://pie.med.utoronto.ca/anesthesiaqr/index.htm"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Emphysema",
                                                                                "https://www.osmosis.org/answers/emphysema"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "EEG for Anaesthesia",
                                                                                "https://eegforanesthesia.iars.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Inhaled Anaesthetics",
                                                                                "https://pubmed.ncbi.nlm.nih.gov/16115976/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # CLINICAL SKILLS
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Clinical Skills",
                                                                        [

                                                                            ("bookmark", (
                                                                                "AFMC",
                                                                                "http://clinicalskills.machealth.ca/index.php/content/toc"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Cognitive Traps",
                                                                                "https://dialogue.cpso.on.ca/2024/03/dont-fall-into-a-cognitive-trap/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Geeky Medics",
                                                                                "https://geekymedics.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Stethopedia",
                                                                                "https://stethopedia.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "The Hub",
                                                                                "http://thehub.utoronto.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "The Rational Clinical Examination",
                                                                                "https://jamanetwork.com/collections/6257/the-rational-clinical-examination"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Virtual Physical Exam",
                                                                                "https://medicine.stanford.edu/news/current-news/standard-news/virtual-physical-exam.html"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # CAREER DEVELOPMENT
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Career Development",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Family Medicine Billing",
                                                                                "https://www.youtube.com/playlist?list=PLGdS4wa7pJWjBHxvR5bwHI_yi-wHL9Vu-"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Family Planning for Medical Trainees",
                                                                                "https://www.familyplanningfordocs.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "HealthForce Ontario Transition into Practice Service (TiPS) Toolkit",
                                                                                "https://www.healthforceontario.ca/en/Home/All_Programs/Practice_Ontario/TiPS"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Mainpro+ Overview",
                                                                                "https://www.cfpc.ca/en/education-professional-development/mainpro/mainpro-overview"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "PARO After Residency",
                                                                                "https://myparo.ca/after-residency/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Review Course in Family Medicine",
                                                                                "https://www.thereviewcourse.com/guidelines"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # EBM
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "EBM",
                                                                        [

                                                                            ("bookmark", (
                                                                                "ACCESSSS McMaster",
                                                                                "https://www.accessss.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ACFP Tools for Practice",
                                                                                "https://gomainpro.ca/tools-for-practice/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "BestBETs",
                                                                                "https://bestbets.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Centre for Effective Practice",
                                                                                "https://cep.health/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Choosing Wisely Canada",
                                                                                "https://choosingwiselycanada.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Choosing Wisely: Things We Do For No Reason",
                                                                                "https://shmpublications.onlinelibrary.wiley.com/journal/15535606/twdfnr-teachingfiles"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "DynaMed",
                                                                                "https://onesearch.library.utoronto.ca/faq/does-u-t-have-access-dynamed"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "TheNNT",
                                                                                "https://www.thennt.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Therapeutics Education Collaboration – Complete BS Medicine Podcast Episode List",
                                                                                "https://therapeuticseducation.org/podcast-episode-list/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "UBC Therapeutics Initiative",
                                                                                "https://www.ti.ubc.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "UpToDate",
                                                                                "https://onesearch.library.utoronto.ca/uptodate"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # EMERGENCY MEDICINE
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Emergency Medicine",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Life in the Fast Lane",
                                                                                "https://litfl.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Older Adult Medicine",
                                                                                "https://q.utoronto.ca/courses/286850/modules"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ECG",
                                                                                "https://geekymedics.com/how-to-read-an-ecg/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Comprehensive Approach to Rural Emergencies",
                                                                                "https://www.thecarecourse.ca/moodle_care/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "MOH ED Peer-to-Peer Program",
                                                                                "https://www.ontariohealth.ca/providing-health-care/clinical-resources-education/emergency-peer-program"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "UBC This Changed My Practice",
                                                                                "https://thischangedmypractice.com/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # ENDOCRINE & METABOLIC
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Endocrine & Metabolic",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Diabetes & Oxidative Stress",
                                                                                "https://pmc.ncbi.nlm.nih.gov/articles/PMC10453126/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Diabetic Nephropathy",
                                                                                "https://calgaryguide.ucalgary.ca/Diabetic-Nephropathy"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Portfolio Diet",
                                                                                "https://ccs.ca/app/uploads/2020/11/Portfolio_Diet_Scroll_editable_eng.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Cholesterol & TGs",
                                                                                "https://www.albertahealthservices.ca/assets/info/nutrition/if-nfs-improve-your-cholesterol-and-triglycerides.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "EVM Clinical Cases",
                                                                                "https://evm.health2media.com/#/menu"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Free Testosterone Calculator",
                                                                                "https://www.issam.ch/freetesto.htm"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CardioRisk Calculator",
                                                                                "https://www.circl.ubc.ca/english/webcardiorisk.html"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Flexible Diuretic Regimen",
                                                                                "https://www.decongest.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Framingham Risk Score",
                                                                                "https://decisionaid.ca/cvd/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "FRAX",
                                                                                "https://frax.shef.ac.uk/FRAX/tool.aspx?country=9"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "HEART Score for Major Cardiac Events",
                                                                                "https://www.mdcalc.com/calc/1752/heart-score-major-cardiac-events"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "MDCalc",
                                                                                "https://www.mdcalc.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "PEER Diabetes Medication",
                                                                                "https://decisionaid.ca/diabetes/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "SPARCtool",
                                                                                "https://www.sparctool.com/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # DERMATOLOGY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Dermatology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "AAD Basic Curriculum",
                                                                                "https://www.aad.org/member/education/residents/bdc"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Canadian Dermatology Association Recognized Products",
                                                                                "https://dermatology.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "DermNet",
                                                                                "https://dermnetnz.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "VisualDx",
                                                                                "https://login.library.utoronto.ca/index.php?url=https://www.visualdx.com/visualdx/7/?age=7"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # DENTISTRY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Dentistry",
                                                                        [

                                                                            ("bookmark", (
                                                                                "City of Toronto Free Dental Care",
                                                                                "https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/dental-and-oral-health-services/free-dental-care/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # FAMILY MEDICINE / PRIMARY CARE
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Primary Care",
                                                                        [

                                                                            ("bookmark", (
                                                                                "The Hub – Family Medicine",
                                                                                "https://thehub.utoronto.ca/family/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CCO Breast Cancer Screening",
                                                                                "https://www.cancercareontario.ca/en/guidelines-advice/cancer-continuum/screening/breast-cancer-high-risk"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Immunizations NACI",
                                                                                "https://www.canada.ca/en/public-health/services/immunization/national-advisory-committee-on-immunization-naci.html"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "BCCDC TB Test",
                                                                                "http://www.bccdc.ca/resource-gallery/Documents/Communicable-Disease-Manual/Chapter%204%20-%20TB/TST%20Quick%20Reference%20Guide.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Diabetes Canada Quick Guide to Healthy Eating",
                                                                                "https://www.diabetes.ca/DiabetesCanadaWebsite/media/Managing-My-Diabetes/Tools%20and%20Resources/just-the-basics.pdf?ext=.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Diabetes Drugs Chart by Dr. McCabe",
                                                                                "https://www.usherbrooke.ca/baladocritique/fileadmin/sites/baladocritique/documents/McCabe_Chart__V7_-_April_2021_-_NIHB_-_EN_-_FINAL.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "FamMedNotes",
                                                                                "https://familymedicinenotes.com/products/copy-of-family-medicine-notes-2023-hard-copy-ebook"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "FM Learner",
                                                                                "https://sites.google.com/view/fmres/105-topics"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Iron Supplementation",
                                                                                "https://www.ontariomidwives.ca/sites/default/files/Iron%20chart%20final%20no%20bleed.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "LearnFM",
                                                                                "https://learnfm.ucalgary.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "myHq/FM",
                                                                                "http://www.myhq.com/public/r/i/risdonc/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "National Health Care for the Homeless Council",
                                                                                "https://nhchc.org/clinical-practice/adapted-clinical-guidelines/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Osteoporosis Canada Calcium Calculator",
                                                                                "https://osteoporosis.ca/calcium-calculator/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Paxlovid Interactions",
                                                                                "https://www.covid19-druginteractions.org/checker"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Private Driver's License Assessment",
                                                                                "https://www.mountsinai.on.ca/care/psych/patient-programs/geriatric-psychiatry/prc-dementia-resources-for-primary-care/community-resources-and-directories/driving-on-road-assessment-services-directory"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Public Health Ontario CT/NG NAAT",
                                                                                "https://www.publichealthontario.ca/en/Laboratory-Services/Test-Information-Index/Chlamydia-trachomatis-NAAT-Swabs#:~:text=First%2Dvoid%20urine%20is%20the,for%20additional%20acceptable%20specimen%20types"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Rainbow Health Ontario",
                                                                                "https://www.rainbowhealthontario.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Rourke Baby Record",
                                                                                "https://www.rourkebabyrecord.ca/downloads.asp"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "SCHC & SHN SCOPE",
                                                                                "https://www.shn.ca/scope/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Sexual Assault Assessment",
                                                                                "https://www.cdc.gov/std/treatment-guidelines/sexual-assault-adults.htm"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "SOAPnote",
                                                                                "https://www.soapnote.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "TST/IGRA Interpreter",
                                                                                "http://tstin3d.com/en/calc.html"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "The Hub – Family Medicine",
                                                                                "https://thehub.utoronto.ca/family/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # GASTROENTEROLOGY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Gastroenterology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Chronic Liver Disease",
                                                                                "https://calgaryguide.ucalgary.ca/wp-content/uploads/2015/05/signs-of-chronic-liver-disease.jpg"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "LiverTox",
                                                                                "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # GENETICS
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Genetics",
                                                                        [

                                                                            ("bookmark", (
                                                                                "OMIM",
                                                                                "https://www.omim.org/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # GERIATRICS / OLDER ADULT
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Older Adult",
                                                                        [

                                                                            ("bookmark", (
                                                                                "PEACH Palliative Care",
                                                                                "https://www.icha-toronto.ca/programs/peach-palliative-education-and-care-for-the-homeless"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "4AT Delirium",
                                                                                "https://www.the4at.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "AD8",
                                                                                "https://www.alz.org/media/documents/ad8-dementia-screening.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "American Geriatrics Society Beers Criteria",
                                                                                "https://agsjournals.onlinelibrary.wiley.com/doi/epdf/10.1111/jgs.18372"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Brief Cognitive Rating Scale (BCRS)",
                                                                                "https://www.navarra.es/NR/rdonlyres/98BBFCB8-461F-49AD-A595-232D6314F8A9/179994/APABCRS052207BarriReisberg1.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Deprescribing.org",
                                                                                "https://deprescribing.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Driving With Dementia",
                                                                                "https://www.drivinganddementia.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Frontal Behavioral Inventory",
                                                                                "https://www.virtualhospice.ca/Assets/FBI_test_Nov0907_20151210172144.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "IQCODE",
                                                                                "https://www.alz.org/media/documents/short-form-informant-questionnaire-decline.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "STOPP/START Criteria",
                                                                                "https://academic.oup.com/ageing/article/44/2/213/2812233"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Older Adult Medicine",
                                                                                "https://q.utoronto.ca/courses/286850/modules"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # GUIDELINES
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Guidelines",
                                                                        [

                                                                            ("bookmark", (
                                                                                "CADDRA Canadian ADHD Resource Alliance",
                                                                                "https://www.caddra.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Canadian Cardiovascular Society",
                                                                                "https://ccs.ca/pocket-guides/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Canadian Immunization Guide",
                                                                                "https://www.canada.ca/en/public-health/services/canadian-immunization-guide.html"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Canadian Task Force on Preventive Health Care",
                                                                                "https://canadiantaskforce.ca/guidelines/published-guidelines/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Cancer Care Ontario",
                                                                                "https://www.cancercareontario.ca/en/cancer-care-ontario/programs/screening-programs"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CANMAT",
                                                                                "https://www.canmat.org/user-login/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Diabetes Canada",
                                                                                "https://www.diabetes.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Hypertension Canada",
                                                                                "https://hypertension.ca/guidelines/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Ontario MOH Menstrual Bleeding",
                                                                                "https://www.hqontario.ca/portals/0/documents/evidence/quality-standards/qs-heavy-menstrual-bleeding-2024-en.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Ontario MOH Pneumococcal Vaccines",
                                                                                "https://www.ontario.ca/files/2024-07/moh-hcp-qs-and-as-pneumococcal-vaccine-transition-en-2024-11-15.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Ontario MOH Routine Immunization Schedule",
                                                                                "https://www.ontario.ca/page/ontarios-routine-immunization-schedule"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Thrombosis Canada",
                                                                                "https://thrombosiscanada.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Immunizations NACI",
                                                                                "https://www.canada.ca/en/public-health/services/immunization/national-advisory-committee-on-immunization-naci.html"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # HAEMATOLOGY & ONCOLOGY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Haematology & Oncology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Blood Malignancies",
                                                                                "https://calgaryguide.ucalgary.ca/overview-of-blood-cell-malignancies/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Iron Deficiency",
                                                                                "https://www.hemequity.com/raise-the-bar-home"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ORBCON Transfusion Resources",
                                                                                "https://transfusionontario.org/en/tag/physicians/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Hematology",
                                                                                "https://conniehzli.notion.site/Hematology-a07678fbd3084be78ad4dc0aeacb249a"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Bloody Easy",
                                                                                "https://transfusionontario.org/en/tag/physicians/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Bloody Easy 5.1",
                                                                                "https://transfusionontario.org/en/bloody-easy-5-blood-transfusions-blood-alternatives-and-transfusion-reactions-a-guide-to-transfusion-medicine-fifth-edition-handbook/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CBC Made Easy",
                                                                                "https://cbcmadeeasy.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Blood Films",
                                                                                "https://imagebank.hematology.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Sunnybrook Education Portal",
                                                                                "https://occeducation.notion.site/Presentations-Handouts-Algorithms-b96d54088ee345069b6d8929a7976285"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # ICD-10
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "ICD-10",
                                                                        [

                                                                            ("bookmark", (
                                                                                "WHO",
                                                                                "https://icd.who.int/browse10/2019/en"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # INFECTIOUS DISEASE
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Infectious Disease",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Antibiotic Treatment",
                                                                                "https://www.antimicrobialstewardship.com/treatment"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "BugDrugDX",
                                                                                "https://www.bugdrugdx.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Microbe Invader",
                                                                                "https://www.microbeinvader.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Shorter is Better",
                                                                                "https://www.bradspellberg.com/shorter-is-better"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Medbullets Gram Negative Bacteria",
                                                                                "https://step1.medbullets.com/microbiology/104193/gram-negative-bacteria"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Antibiotics Spreadsheet",
                                                                                "https://therapeuticseducation.org/sites/therapeuticseducation.org/files/Antibiotic_Sensitivity_FINAL_V4_Sheet1.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Antibiotics Spreadsheet 2024",
                                                                                "https://therapeuticseducation.org/wp-content/uploads/2024/05/Antibiotic-Sensitivity-27-MAY-2024_FINAL.pdf"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # MEDICINE
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Medicine",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Armando Hasudungan",
                                                                                "https://armandoh.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Calgary Blackbook",
                                                                                "https://blackbook.ucalgary.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Calgary Cards",
                                                                                "https://cards.ucalgary.ca/login?url=/collection"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Calgary Guide",
                                                                                "https://calgaryguide.ucalgary.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Clinical Problem Solvers",
                                                                                "https://clinicalproblemsolving.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ddxof",
                                                                                "https://ddxof.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Emma Holliday Internal Medicine",
                                                                                "https://www.youtube.com/watch?v=tePyPCNvI2Q"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ICU OnePager",
                                                                                "https://onepagericu.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "MacHealth",
                                                                                "https://machealth.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "McMaster Pathophysiology Review",
                                                                                "http://www.pathophys.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "PDx",
                                                                                "https://physicaldiagnosispdx.com/about-the-website/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Sketchy Medicine",
                                                                                "https://sketchymedicine.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "White Coat Syndrome",
                                                                                "https://whitecoats.web.app/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Zero To Finals",
                                                                                "https://zerotofinals.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "MSH Drive",
                                                                                "https://drive.google.com/drive/folders/1JqmYeKW13BD-z9S2q_XWsScJI5U7s6qD"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Internal Medicine",
                                                                                "https://conniehzli.notion.site/Internal-Medicine-f3ab12681d1946e3bf58e98448c41b1e"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Normal Lab Values",
                                                                                "https://mcc.ca/examinations-assessments/resources-to-help-with-exam-prep/normal-lab-values/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Diagnostic Frameworks",
                                                                                "https://clinicalproblemsolving.com/reasoning-content/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Internal Videos",
                                                                                "https://mega.nz/folder/jtRXQazS#5_PlS7ca_bvC1OAnsfxXeA"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Physical Diagnosis PDX",
                                                                                "https://physicaldiagnosispdx.com/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # NEPHROLOGY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Nephrology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "CKD Referral Ontario Renal Network",
                                                                                "https://www.ontariorenalnetwork.ca/sites/renalnetwork/files/assets/kidneywise-outpatientnephrologyreferralform.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "KDIGO Infographics",
                                                                                "https://kdigo.org/infographics/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Kidney Failure Risk Equation (KFRE)",
                                                                                "https://kidneyfailurerisk.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ProteinLevels",
                                                                                "https://edren.org/ren/wp-content/uploads/2023/04/Proteinuria_interpretation-1.png"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Diabetic Nephropathy",
                                                                                "https://calgaryguide.ucalgary.ca/diabetic-nephropathy-pathogenesis/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Diabetic Nephropathy Ox1",
                                                                                "https://pmc.ncbi.nlm.nih.gov/articles/PMC10453126/#:~:text=Oxidative%20stress%20disrupts%20normal%20renal,%2C%20numbness%2C%20and%20impaired%20sensations"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Diabetic Nephropathy Ox2",
                                                                                "https://cardiab.biomedcentral.com/articles/10.1186/s12933-023-01965-7"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "NephSIM",
                                                                                "https://nephsim.com/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # NEUROLOGY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Neurology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "AHS Migraine",
                                                                                "https://www.specialistlink.ca/assets/pdf/CZ_Neurology_HeadacheMigraine_Pathway.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Migraine Canada Migraine Management",
                                                                                "https://migrainecanada.org/%20library/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Stroke AlphaFIM",
                                                                                "https://www.corhealthontario.ca/03-OSN-Backgrounder-AlphaFIM-August-21-2014.pdf"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # OB/GYN
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "OB/Gyn",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Cervical Screening",
                                                                                "https://www.cancercareontario.ca/sites/ccocancare/files/assets/Ontario-Cervical-Screening-Program-Recommendations-for-Cervical-Screening-and-Colposcopy-with-HPV-testing.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Breast Screening",
                                                                                "https://www.cancercareontario.ca/en/types-of-cancer/breast-cancer/screening"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Breast Screening – High Risk",
                                                                                "https://www.cancercareontario.ca/en/guidelines-advice/cancer-continuum/screening/breast-cancer-high-risk"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "MotherToBaby",
                                                                                "https://mothertobaby.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Breastfeeding",
                                                                                "https://huckleberrycare.com/blog/breastfeeding"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Breastfeeding Evidence",
                                                                                "https://internationalbreastfeedingjournal.biomedcentral.com/articles/10.1186/s13006-019-0224-y"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Anti-Ro Antibody",
                                                                                "https://www.southtees.nhs.uk/services/pathology/tests/anti-ro-antibody/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ATA Thyroid Disease During Pregnancy",
                                                                                "https://eguideline.guidelinecentral.com/i/789888-thyroid-disease-during-pregnancy/0?"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Benign Uterine Conditions",
                                                                                "https://machealth.ca/programs/buc/m/resources"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "MenoNotes",
                                                                                "https://www.menopause.org/publications/consumer-publications/-i-menonotes-i-"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "MGH Center for Women's Mental Health",
                                                                                "https://womensmentalhealth.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "MQ6 Menopause Management",
                                                                                "https://mq6.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "NIH LactMed Drugs and Lactation",
                                                                                "https://www.ncbi.nlm.nih.gov/books/NBK501922/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Postpartum Support International",
                                                                                "https://www.postpartum.net/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Preeclampsia Risk Fetal Medicine Foundation",
                                                                                "https://fetalmedicine.org/research/assess/preeclampsia/first-trimester"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Prenatal Checklist",
                                                                                "http://thehub.utoronto.ca/family/wp-content/uploads/2016/09/Sunnybrook-DFCM-Prenatal-Checklist-Nov-2018-Final.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Prenatal Screening Ontario",
                                                                                "https://www.prenatalscreeningontario.ca/en/pso/index.aspx"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Public Health Agency of Canada Postpartum Care",
                                                                                "https://www.canada.ca/content/dam/hc-sc/documents/services/publications/healthy-living/maternity-newborn-care-guidelines-chapter-5/maternity-guidelines-chapter-5-en.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "SOGC Menopause & U",
                                                                                "https://www.menopauseandu.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "SOGC Pregnancy Info",
                                                                                "https://www.pregnancyinfo.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "SOGC Sex & U",
                                                                                "https://www.sexandu.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "SOGC Your Period",
                                                                                "https://www.yourperiod.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Trial of Labour After Caesarean (TOLAC)",
                                                                                "https://www.trialoflabour.to/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # OPHTHALMOLOGY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Ophthalmology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "EyeTube",
                                                                                "https://eyetube.net/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Carotid Cavernous Fistula",
                                                                                "https://www.nejm.org/doi/full/10.1056/NEJMicm1311966"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "V Symphony Lectures",
                                                                                "https://www.vsymphony.org/home/lecture-archive"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "AAPOS Information for Patients and Families",
                                                                                "https://aapos.org/patient/eye-terms"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Common Abbreviations",
                                                                                "https://www.spokaneeye.com/assets/PDFs/b2f4ccab4f/Ophthalmic-Abbreviations.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "COS Screening for open-angle glaucoma",
                                                                                "https://opto.ca/sites/default/files/resources/documents/glaucoma_-_decision-basilious-1-at_english.pdf"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # ORTHOPAEDICS
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Orthopaedics",
                                                                        [

                                                                            ("bookmark", (
                                                                                "AAOS OrthoInfo",
                                                                                "https://orthoinfo.aaos.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Bone Tumours",
                                                                                "https://radiologyassistant.nl/musculoskeletal/bone-tumors/sclerotic-tumors"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Casting Module",
                                                                                "https://elentra.healthsci.queensu.ca/assets/modules/cast-application/index.html"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "General Neck Stretches",
                                                                                "https://www.dcorthodocs.com/docs/oms/Neck%20Stretches.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Hipfit10",
                                                                                "https://www.hipfit10.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Rheum Tutor Injection Techniques",
                                                                                "https://www.rheumtutor.com/injection-techniques/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "MSK Examination Videos",
                                                                                "https://www.rheumtutor.com/msk-examination/videos/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # PALLIATIVE CARE
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Palliative Care",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Advance Care Planning",
                                                                                "https://www.advancecareplanning.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Pallium Canada",
                                                                                "https://www.pallium.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Serious Illness Conversation Guide",
                                                                                "https://www.ariadnelabs.org/wp-content/uploads/2023/05/Serious-Illness-Conversation-Guide.2023-05-18.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Symptom Guidelines",
                                                                                "https://www.fraserhealth.ca/employees/clinical-resources/hospice-palliative-care"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "UHN Conversation Lab",
                                                                                "https://www.uhn.ca/healthcareprofessionals/conversation_lab"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # PATHOLOGY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Pathology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Virtual Slide Box UMich",
                                                                                "https://www.pathology.med.umich.edu/slides/search.php?collection=AndeaMol&dxview=show"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # PATIENT EDUCATION
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Patient Education",
                                                                        [

                                                                            ("bookmark", (
                                                                                "AHS Blood Pressure Handout",
                                                                                "https://www.albertahealthservices.ca/assets/info/nutrition/if-nfs-nutrition-and-lifestyle-choices-to-manage-bp.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Association of Migraine Disorders Supplements Handout",
                                                                                "https://www.migrainedisorders.org/wp-content/uploads/2020/04/Migraine-Patient-Brochure-English.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Canada's Food Guide First Nations, Inuit and Métis",
                                                                                "https://www.canada.ca/en/health-canada/services/food-nutrition/reports-publications/eating-well-canada-food-guide-first-nations-inuit-metis.html"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CSEP 24-Hour Movement Guidelines",
                                                                                "https://csepguidelines.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CSEP Pre-Exercise Screening",
                                                                                "https://csep.ca/wp-content/uploads/2021/05/GETACTIVEQUESTIONNAIRE_ENG.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Half Your Plate",
                                                                                "https://www.halfyourplate.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "LifestyleRx Diabetes Reversal Program",
                                                                                "https://lifestylerx.io/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Physical activity is medicine: Prescribe it",
                                                                                "https://www.ti.ubc.ca/2022/07/13/137-physical-activity-is-medicine-prescribe-it/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Physical Activity Vital Sign",
                                                                                "https://www.exerciseismedicine.org/assets/page_documents/EIM%20Physical%20Activity%20Vital%20Sign.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "RxFiles Physical Activity Prescription",
                                                                                "https://www.rxfiles.ca/rxfiles/uploads/documents/Exercise-RxFiles-Rx.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "RxFiles SADMANS",
                                                                                "https://www.rxfiles.ca/rxfiles/uploads/documents/SADMANS-Rx.pdf"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # PHARMACOLOGY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Pharmacology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "LiverTox Drug-Induced Liver Injury",
                                                                                "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Micromedex",
                                                                                "https://www.micromedexsolutions.com/home/dispatch"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ODB Formulary Search",
                                                                                "https://www.formulary.health.gov.on.ca/formulary/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "RxFiles",
                                                                                "https://www.rxfiles.ca/rxfiles/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "TaperMD",
                                                                                "https://tapermd.com/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # POCUS
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "POCUS",
                                                                        [

                                                                            ("bookmark", (
                                                                                "5-Minute Sono",
                                                                                "https://coreultrasound.com/5ms/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "eFAST",
                                                                                "https://pie.med.utoronto.ca/POCUS/POCUS_content/efast.html"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "SONO.GALLERY",
                                                                                "https://sono.gallery/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "The POCUS Atlas",
                                                                                "https://www.thepocusatlas.com/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # PSYCHIATRY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Psychiatry",
                                                                        [

                                                                            ("bookmark", (
                                                                                "BPD Mnemonic",
                                                                                "https://www.thecarlatreport.com/ext/resources/wp-content/uploads/2017/06/TCPR_June2017_IDESPAIRR-A_Mnomic_for_Diagnosing_BPD.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Stahl Psychopharmacology",
                                                                                "https://www.amazon.ca/Stahls-Essential-Psychopharmacology-Neuroscientific-Applications/dp/1107686466"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Drug Checking",
                                                                                "https://drugchecking.community/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Somatization",
                                                                                "https://keltymentalhealth.ca/somatization"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ADHD Medication Follow-Up",
                                                                                "https://www.caddra.ca/cms4/pdfs/caddraGuidelines2011ClinicianForm.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ADHD Self-Report Scale (ASRS)",
                                                                                "https://www.caddra.ca/wp-content/uploads/ASRS.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ADHD Weiss WFIRS-S",
                                                                                "https://www.caddra.ca/wp-content/uploads/WFIRS-S.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Aid To Capacity Evaluation",
                                                                                "https://www.psychdb.com/_media/teaching/on/mha/3_an_aid_to_capacity_evaluation.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Anxiety Canada MindShift CBT App",
                                                                                "https://www.anxietycanada.com/resources/mindshift-cbt/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CADDRA ADHD Assessment",
                                                                                "https://www.caddra.ca/public-information/adults/forms/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CADDRA ADHD Practice Guidelines",
                                                                                "https://adhdlearn.caddra.ca/wp-content/uploads/2022/08/Canadian-ADHD-Practice-Guidelines-4.1-January-6-2021.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CAMESA Guidelines Antipsychotic Monitoring in Paediatrics",
                                                                                "https://papers.ucalgary.ca/paediatrics/assets/antipsychotic-safety.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CAMH ADHD Resources",
                                                                                "https://www.camh.ca/-/media/education-files/community-resource-sheets/adhd-adults-pfls-resource2023.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Consent And Capacity Board",
                                                                                "http://www.ccboard.on.ca/scripts/english/index.asp"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Free Online CBT Workbook",
                                                                                "https://cogbtherapy.com/free-online-cbt-workbook"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Health Care Consent Act, 1996",
                                                                                "https://www.ontario.ca/laws/statute/96h02"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Informed Consent and Capacity Assessment",
                                                                                "https://www.psychdb.com/teaching/on/consent-capacity"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Mindrelief Workshops",
                                                                                "https://www.mindrelief.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "PsychDB",
                                                                                "https://www.psychdb.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "SwitchRx",
                                                                                "https://www.switchrx.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Togetherall",
                                                                                "https://togetherall.com/en-ca/?from=bwwca%2Fv2%2FHome.aspx"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # PSYCHOTHERAPY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Psychotherapy",
                                                                        [

                                                                            ("bookmark", (
                                                                                "DECODE Insomnia Clinic",
                                                                                "https://www.decodeinsomnia.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "AbilitiCBT",
                                                                                "https://ontario.abiliticbt.com/home"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CCI Health",
                                                                                "https://www.cci.health.wa.gov.au/Resources/Looking-After-Yourself"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CMHA BounceBack Ontario",
                                                                                "https://bouncebackontario.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "MindBeacon",
                                                                                "https://www.mindbeacon.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Ontario Mental Health and Addictions Programs and Resources",
                                                                                "https://www.ontariohealth.ca/about-us/our-programs/clinical-quality-programs/mental-health-addictions/programs-resources#ontario-structured-psychotherapy-for-depression-and-anxiety-disorders"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Ontario Structured Psychotherapy (OSP) Program",
                                                                                "https://www.theroyal.ca/osp"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # RADIOLOGY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Radiology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "CXR Practice",
                                                                                "https://radiopaedia.org/playlists/32381?lang=us"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CXR ABCDEFGHI",
                                                                                "https://radiopaedia.org/articles/chest-radiograph-assessment-using-abcdefghi"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "CXR Images",
                                                                                "https://images.app.goo.gl/KtPCkGWbCTabLBiCA"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Radiology",
                                                                                "https://www.auntminnie.com/index.aspx?sec=def"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "ChestXRs1",
                                                                                "https://sites.google.com/view/cxrsmadeeasy"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "LearningRadiology",
                                                                                "http://learningradiology.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Chest Radiograph ABCDEFGHI",
                                                                                "https://radiopaedia.org/articles/chest-radiograph-assessment-using-abcdefghi"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Chest X Ray Practice",
                                                                                "https://radiopaedia.org/playlists/32381?lang=us"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # RESPIROLOGY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Respirology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "ACQ5",
                                                                                "https://asthma.org.au/health-professionals/acq5/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "RESPTREC Resources",
                                                                                "https://www.lungsask.ca/health-professionals/resptrec-resources"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # RHEUMATOLOGY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Rheumatology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "RheumTutor",
                                                                                "https://www.rheumtutor.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Antibodies",
                                                                                "https://www.southtees.nhs.uk/services/pathology/tests/anti-ro-antibody/"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # PALLIATIVE CARE
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Palliative Care",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Advance Care Planning",
                                                                                "https://www.advancecareplanning.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Pallium Canada",
                                                                                "https://www.pallium.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Serious Illness Conversation Guide",
                                                                                "https://www.ariadnelabs.org/wp-content/uploads/2023/05/Serious-Illness-Conversation-Guide.2023-05-18.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Symptom Guidelines",
                                                                                "https://www.fraserhealth.ca/employees/clinical-resources/hospice-palliative-care"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "UHN Conversation Lab",
                                                                                "https://www.uhn.ca/healthcareprofessionals/conversation_lab"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # QUALITY IMPROVEMENT
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Quality Improvement",
                                                                        [

                                                                            ("bookmark", (
                                                                                "AMA AAMC Guide to Language, Narrative, and Concepts",
                                                                                "https://www.ama-assn.org/system/files/ama-aamc-equity-guide.pdf"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "DFCM Patient Engagement Toolbox",
                                                                                "https://www.dfcm.utoronto.ca/patient-engagement-toolbox"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "U of T DFCM Methods Toolbox",
                                                                                "https://dfcm.utoronto.ca/qi-methods-toolbox"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # REFUGEE HEALTH
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Refugee Health",
                                                                        [

                                                                            ("bookmark", (
                                                                                "Interim Federal Health Program Providers Search",
                                                                                "https://ifhp.medaviebc.ca/en/providers-search"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Refugees and Asylum | Canada.ca",
                                                                                "https://www.canada.ca/en/immigration-refugees-citizenship/services/refugees.html"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # SURGERY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Surgery",
                                                                        [

                                                                            ("bookmark", (
                                                                                "TeachMeSurgery",
                                                                                "https://teachmesurgery.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "TVASurg",
                                                                                "https://pie.med.utoronto.ca/TVASurg/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Surgery Skills",
                                                                                "https://surgeryskills.com/surgeryskills-courses/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Surgery Tips",
                                                                                "https://drive.google.com/drive/folders/19OwEQbSuRQhEFSuH8iIfwsQbW-nvKEj4"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Suture Basics",
                                                                                "https://www.youtube.com/watch?v=AOfdq-h1WMg"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # UROLOGY
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Urology",
                                                                        [

                                                                            ("bookmark", (
                                                                                "CUA Patient Handouts",
                                                                                "https://www.cua.org/patient-information-and-brochures"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # LITERATURE
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Literature",
                                                                        [

                                                                            ("bookmark", (
                                                                                "PubMed",
                                                                                "https://www-ncbi-nlm-nih-gov.myaccess.library.utoronto.ca/pubmed?otool=icautilib"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Databases",
                                                                                "https://onesearch.library.utoronto.ca/popular-databases"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Gerstein",
                                                                                "https://gerstein.library.utoronto.ca/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "bioRxiv",
                                                                                "https://www.biorxiv.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Connected Papers",
                                                                                "https://www.connectedpapers.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Cochrane",
                                                                                "https://login.library.utoronto.ca/index.php?url=https://www.cochranelibrary.com/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "UpToDate",
                                                                                "https://guides.library.utoronto.ca/uptodate"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # SICKKIDS
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "SickKids",
                                                                        [

                                                                            ("bookmark", (
                                                                                "My Schedule",
                                                                                "http://www.medrez.net/view.php?r=de21oxd4d"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "MR Scheduling",
                                                                                "https://www.medrez.net/view.php?a=ji9w8p1zn"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Leave Request",
                                                                                "https://surveys.sickkids.ca/surveys/?s=NKM4L84XLXKYTEE8"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),


                                                                # ============================================
                                                                # EXAMS
                                                                # ============================================

                                                                (
                                                                    "folder",
                                                                    (
                                                                        "Exams",
                                                                        [

                                                                            ("bookmark", (
                                                                                "UWorld Description",
                                                                                "https://www.uworld.com/account/app/v16/subscriptions"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "MedArc Practice Bank",
                                                                                "https://q.utoronto.ca/courses/394271"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "USMLE Step 2",
                                                                                "https://www.usmle.org/exam-resources/step-2-ck-materials"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Schedule USMLE",
                                                                                "https://www.prometric.com/exams/usmle"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Aquifer",
                                                                                "https://aquifer.org/"
                                                                            )),

                                                                            ("bookmark", (
                                                                                "Drive",
                                                                                "https://drive.google.com/drive/folders/1731o4UM_rY5rd31KzMs9HFvNaKUU8-Ly"
                                                                            )),

                                                                        ]
                                                                    )
                                                                ),

                                                            ]
                                                        )
                                                    ),

                                                ]
                                            )
                                        ),

                                    ]
                                )
                            ),

                        ]
                    )
                ),

            ]
        )
    ),

]


# ============================================================
# GENERATE HTML
# ============================================================

html = """<!DOCTYPE NETSCAPE-Bookmark-file-1>
<!-- Safari Residency Bookmarks -->
<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">
<TITLE>Safari Residency Bookmarks</TITLE>
<H1>Safari Residency Bookmarks</H1>

<DL><p>
"""


for item in bookmarks:

    item_type, value = item

    if item_type == "bookmark":
        html += bookmark(value[0], value[1])

    elif item_type == "folder":
        html += folder(value[0], value[1])


html += "</DL><p>\n"


# ============================================================
# WRITE FILE
# ============================================================

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(html)


# ============================================================
# CHECK FOR DUPLICATE URLS
# ============================================================

urls = []


def collect_urls(items):

    for item in items:

        item_type, value = item

        if item_type == "bookmark":
            urls.append(value[1])

        elif item_type == "folder":
            collect_urls(value[1])


collect_urls(bookmarks)

duplicates = sorted({
    url for url in urls
    if urls.count(url) > 1
})


# ============================================================
# RESULTS
# ============================================================

print()
print("=" * 60)
print("Safari bookmark file created")
print("=" * 60)
print()

print(f"Output file:")
print(f"    {OUTPUT_FILE}")
print()

print(f"Total bookmarks:")
print(f"    {len(urls)}")
print()

print(f"Unique URLs:")
print(f"    {len(set(urls))}")
print()

if duplicates:

    print("WARNING: Duplicate URLs found:")
    print()

    for url in duplicates:
        print(f"    {url}")

else:

    print("Duplicate check:")
    print("    PASSED — every URL appears exactly once")

print()
print("Import into Safari:")
print()
print("Safari → File → Import From → Bookmarks HTML File…")
print()