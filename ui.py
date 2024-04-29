import streamlit as st
from system import System
from streamlit_pdf_viewer import pdf_viewer
import os
from record import Record

st.title('Nurse/Doctor portal')
st.write('This is a portal for nurses and doctors to view the priority of patients and their health summary')

system = System()
patient_orders = system.check_patients_order()
print(patient_orders)
st.subheader('Patients order:')
count = 0
for patient in patient_orders:
    count += 1
    st.markdown(str(count)+  ". **" + patient["first_name"] + " " + patient["last_name"] + "**" + " - ID: " + str(patient["_id"]) + " - Priority: " + str(patient["order"]) + " - Room: " + patient["room_number"])
    st.write("Notes: ", patient["note"])
    st.write("Process status: ", patient["process"])
    patient_id = str(patient["_id"])
    
    view_agree = st.checkbox('View patient details', key=patient_id)
    process_agree = st.checkbox('Process patient', key=patient_id + "_process")

    view_qr = st.checkbox('View QR code', key=patient_id + "_qr")

    if view_agree:
        record_dir = "./records/patient_" + patient_id + ".pdf"
        if os.path.exists(record_dir):
            pdf_viewer(record_dir)
        else:
            st.write('No record found. Try making a chat with the patient first')

    if view_qr:
        st.image("./qr_code/patient_" + patient_id + "_qrcode.png")

    if process_agree:
        system.process_patient(patient_id)
        st.write('Patient processed successfully')

    st.markdown('#')
    # else:
    #     system.process_patient(patient_id)
        

    

# if option == 'View Priority of Patients':
#     system = System()
#     patient_orders = system.check_patients_order()
#     st.write('Patients order:')
#     print(patient_orders)
#     for patient in patient_orders:
#         ID = patient.split('ID: ')[1]
#         st.write(patient)
#         st.checkbox('View patient details', key=ID)
    
# elif option == 'Medical PDF':
#     patient_id = st.text_input('Enter the patient ID or name:')
#     if patient_id:
#         record_dir = "./records/patient_" + patient_id + ".pdf"
#         pdf_viewer(record_dir)

# elif option == 'Create new patient':
#     pass