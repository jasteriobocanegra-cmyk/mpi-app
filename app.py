import streamlit as st
from fpdf import FPDF
import datetime, os

st.set_page_config(page_title="MPI Oficial", layout="wide")
st.title("🏗️ MPI - Informe OFICIAL V3")

with st.form("datos"):
    c1,c2,c3,c4 = st.columns(4)
    f_muestreo = c1.date_input("Fecha Muestreo", datetime.date(2026,5,18))
    f_recepcion = c2.date_input("Fecha Recepción", datetime.date(2026,5,19))
    f_informe = c3.date_input("Fecha Informe", datetime.date.today())
    n_informe = c4.text_input("Núm. Informe", "MPI-C-486/26")

    cliente = st.text_input("Cliente", "Organismo coordinador de las universidades para el Bienestar Benito Juárez García")
    direccion = st.text_input("Dirección", "Rabón grande zona ocho en Villa Allende, Coatzacoalcos. Veracruz")
    nombre_proy = st.text_input("Nombre Proyecto", "Universidad del bienestar Benito Juárez García sede Coatzacoalcos")
    ubicacion_proy = st.text_input("Ubicación Proyecto", "Rabón grande zona ocho en Villa Allende, Coatzacoalcos, Veracruz.")
    atn = st.text_input("At'n", "Vianey Martínez")

    c1,c2,c3,c4 = st.columns(4)
    num_muestras = c1.text_input("Núm. muestras", "04")
    elemento = c2.text_input("Elemento", "Losa de azotea")
    localizacion = c3.text_input("Localización", "Modulo de Aula F")
    volumen = c4.text_input("Volumen m3", "28")

    c1,c2,c3,c4,c5 = st.columns(5)
    n_muestra = c1.text_input("N.º muestra", "01")
    concreto_por = c2.text_input("Concreto por", "Universidad Bienestar")
    revenimiento = c3.text_input("Revenimiento", "14")
    tipo_res = c4.text_input("Tipo Resistencia", "28 Días")
    res_proyecto = c5.number_input("Resistencia proyecto", value=250)

    st.write("--- 4 Especímenes ---")
    datos_ensayo=[]
    for i in range(4):
        cols=st.columns(5)
        fe=cols[0].date_input(f"Fecha {i+1}", datetime.date(2026,5,25) if i==0 else datetime.date(2026,6,1) if i==1 else datetime.date(2026,6,15), key=f"fe{i}")
        ho=cols[1].text_input(f"Hora {i+1}", ["11:20","10:05","10:50","11:00"][i], key=f"ho{i}")
        ed=cols[2].number_input(f"Edad {i+1}", value=[7,14,28,28][i], key=f"ed{i}")
        ca=cols[3].number_input(f"Carga kgf {i+1}", value=[28751,31490,33330,33710][i], key=f"ca{i}")
        ar=cols[4].number_input(f"Area {i+1}", value=176.71, key=f"ar{i}")
        datos_ensayo.append([fe,ho,ed,ar,ca])
    obs=st.text_area("Observaciones","")
    go=st.form_submit_button("GENERAR PDF OFICIAL", type="primary")

if go:
    def calc(ca,ar):
        kgf=ca/ar if ar else 0
        mpa=kgf*0.0980665
        porc=kgf/res_proyecto*100 if res_proyecto else 0
        return round(kgf), round(mpa,1), int(round(porc))
    res=[]
    for fe,ho,ed,ar,ca in datos_ensayo:
        kgf,mpa,porc=calc(ca,ar)
        res.append([fe,ho,ed,ar,ca,kgf,mpa,porc])
    prom_vals=[r[5] for r in res if r[2]==28]
    prom_kgf=sum(prom_vals)/len(prom_vals) if prom_vals else 0
    prom_mpa=prom_kgf*0.0980665

    pdf=FPDF('L','mm','A4')
    pdf.add_page()
    # HEADER CON LOGO
    if os.path.exists("mpi_logo.png"):
        pdf.image("mpi_logo.png", x=10, y=5, w=20)
    pdf.set_font("Arial","B",9)
    pdf.set_xy(35,5)
    pdf.multi_cell(180,4,"LABORATORIO DE MATERIALES DE LA INDUSTRIA DE LA CONSTRUCCIÓN\nMiguel Ángel de Quevedo 702, Centro, C.P. 96400 Coatzacoalcos, Veracruz, México\nLa CALIDAD no es una medida... es tu GARANTÍA.", align='C')
    pdf.ln(4)
    pdf.set_font("Arial","B",14)
    pdf.cell(0,8,"Informe de Resistencia a la compresión de Especímenes cilíndricos", align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    def tabla_fechas():
        pdf.set_font("Arial","B",8)
        pdf.set_fill_color(130,170,227)
        W=[70,70,70,67]
        for i,h in enumerate(["Fecha de Muestreo","Fecha de recepción","Fecha de Informe","Núm. de informe"]):
            pdf.cell(W[i],6,h,1,0,'C',True)
        pdf.ln()
        pdf.set_font("Arial","",8)
        for i,v in enumerate([str(f_muestreo),str(f_recepcion),str(f_informe),n_informe]):
            pdf.cell(W[i],6,v,1,0,'C')
        pdf.ln(8)
    tabla_fechas()

    pdf.set_font("Arial","B",10)
    pdf.cell(0,6,"Datos Generales", align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Arial","B",8)
    pdf.set_fill_color(130,170,227)
    def row(label,val):
        pdf.cell(60,5,label,1,0,'L',True)
        pdf.set_font("Arial","",8)
        pdf.cell(217,5,val,1,0,'L')
        pdf.ln()
        pdf.set_font("Arial","B",8)
    row("Cliente:",cliente)
    row("Dirección:",direccion)
    row("Nombre del Proyecto:",nombre_proy)
    row("Ubicación del Proyecto:",ubicacion_proy)
    row("At´n:",atn)
    pdf.ln(2)
    pdf.set_font("Arial","B",10)
    pdf.cell(0,6,"Datos de Colado", align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Arial","B",7)
    pdf.cell(30,8,"Núm. de muestras",1,0,'C',True)
    pdf.cell(40,8,"Elemento colado",1,0,'C',True)
    pdf.cell(137,8,"Localización de elemento colado (Edificación, nivel, eje, etc.)",1,0,'C',True)
    pdf.cell(70,8,"Volumen colado (m³)",1,0,'C',True)
    pdf.ln()
    pdf.set_font("Arial","",8)
    pdf.cell(30,6,num_muestras,1,0,'C')
    pdf.cell(40,6,elemento,1,0,'C')
    pdf.cell(137,6,localizacion,1,0,'C')
    pdf.cell(70,6,volumen,1,0,'C')
    pdf.ln(8)

    pdf.set_font("Arial","B",7)
    W2=[20,45,25,25,30,25,40]
    H2=["N.º de muestra","Concreto elaborado por:","Número de unidad","Número de remisión","Revenimiento (cm)","Tipo de Resistencia","Resistencia de proyecto (kgf/cm²)"]
    for i,h in enumerate(H2):
        pdf.cell(W2[i],10,h,1,0,'C',True)
    pdf.ln()
    pdf.set_font("Arial","",8)
    for i,v in enumerate([n_muestra, concreto_por, "-", "-", revenimiento, tipo_res, str(res_proyecto)]):
        pdf.cell(W2[i],6,v,1,0,'C')
    pdf.ln(10)

    # TABLA RESULTADOS CORREGIDA
    pdf.set_font("Arial","B",6)
    pdf.set_fill_color(130,170,227)
    cw=[14,14,22,18,12,14,18,12,10,12,10,12]
    y0=pdf.get_y()
    # header 1
    pdf.cell(cw[0],12,"N.º de\nmuestra",1,0,'C',True)
    pdf.cell(cw[1],12,"N.º. de\nespécimen",1,0,'C',True)
    pdf.cell(cw[2],12,"Fecha de ensayo",1,0,'C',True)
    pdf.cell(cw[3],12,"Hora de\nensayo (h)",1,0,'C',True)
    pdf.cell(cw[4],12,"Edad en\ndías",1,0,'C',True)
    pdf.cell(cw[5],12,"Área\n(cm2)",1,0,'C',True)
    pdf.cell(cw[6],12,"Carga\nMáxima N\n(kgf)",1,0,'C',True)
    pdf.cell(cw[7]+cw[8],6,"Resistencia",1,0,'C',True)
    pdf.cell(cw[9]+cw[10],6,"Resistencia\npromedio",1,0,'C',True)
    pdf.cell(cw[11],12,"Porcentaje\n(%)",1,0,'C',True)
    pdf.ln()
    pdf.set_x(10+cw[0]+cw[1]+cw[2]+cw[3]+cw[4]+cw[5]+cw[6])
    pdf.cell(cw[7],6,"kgf/cm2",1,0,'C',True)
    pdf.cell(cw[8],6,"MPa",1,0,'C',True)
    pdf.cell(cw[9],6,"kgf/cm2",1,0,'C',True)
    pdf.cell(cw[10],6,"MPa",1,0,'C',True)
    pdf.ln()

    pdf.set_font("Arial","",7)
    for idx,r in enumerate(res):
        fe,ho,ed,ar,ca,kgf,mpa,porc=r
        pdf.cell(cw[0],5,n_muestra,1,0,'C')
        pdf.cell(cw[1],5,str(idx+1).zfill(2),1,0,'C')
        pdf.cell(cw[2],5,str(fe),1,0,'C')
        pdf.cell(cw[3],5,str(ho),1,0,'C')
        pdf.cell(cw[4],5,str(ed),1,0,'C')
        pdf.cell(cw[5],5,str(ar),1,0,'C')
        pdf.cell(cw[6],5,str(int(ca)),1,0,'C')
        pdf.cell(cw[7],5,str(kgf),1,0,'C')
        pdf.cell(cw[8],5,str(mpa),1,0,'C')
        if idx==0 or idx==1:
            pdf.cell(cw[9],5,"",1,0,'C')
            pdf.cell(cw[10],5,"",1,0,'C')
        elif idx==2:
            # merge 2 rows
            pdf.cell(cw[9],10,str(int(round(prom_kgf))),1,0,'C')
            pdf.cell(cw[10],10,str(int(round(prom_mpa))),1,0,'C')
        # else idx==3 no pintamos promedio, ya está
        pdf.cell(cw[11],5,str(porc),1,0,'C')
        pdf.ln()
        if idx==2:
            # en la siguiente iteración, ya no repetir celdas de promedio
            # ajustamos X manualmente para que no se descuadre
            pass

    pdf.ln(2)
    pdf.set_font("Arial","",7)
    pdf.cell(0,4,"Los resultados reportados amparan únicamente las muestras ensayadas.", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0,4,f"Observaciones: {obs}", new_x="LMARGIN", new_y="NEXT")

    out=bytes(pdf.output())
    st.download_button("⬇️ DESCARGAR PDF YA CORREGIDO", out, file_name=f"{n_informe}.pdf", mime="application/pdf", use_container_width=True)