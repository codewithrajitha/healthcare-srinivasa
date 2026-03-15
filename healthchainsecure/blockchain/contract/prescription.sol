// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract PrescriptionRecord {

    struct Prescription {
        uint256 prescription_id;
        uint256 booking_id;
        string prescription_text;
        string report;
        string date;
        string doctor_name;
        string patient_name;
    }

    mapping(uint256 => Prescription) private prescriptions;
    uint256[] private prescriptionIds;
    uint256 private index_prescription = 0;

    function addPrescription(
        uint256 booking_id,
        string memory prescription_text,
        string memory report,
        string memory date,
        string memory doctor_name,
        string memory patient_name
    ) public {
        index_prescription += 1;
        prescriptionIds.push(index_prescription);

        prescriptions[index_prescription] = Prescription(
            index_prescription,
            booking_id,
            prescription_text,
            report,
            date,
            doctor_name,
            patient_name
        );
    }

    function getPrescription(uint256 id)
        public
        view
        returns (
            uint256,
            uint256,
            string memory,
            string memory,
            string memory,
            string memory,
            string memory
        )
    {
        Prescription memory p = prescriptions[id];
        return (
            p.prescription_id,
            p.booking_id,
            p.prescription_text,
            p.report,
            p.date,
            p.doctor_name,
            p.patient_name
        );
    }

    function getAllPrescriptionIds() public view returns (uint256[] memory) {
        return prescriptionIds;
    }

    function getPrescriptionByBooking(uint256 booking_id)
        public
        view
        returns (uint256[] memory)
    {
        uint256[] memory temp = new uint256[](prescriptionIds.length);
        uint256 count = 0;

        for (uint256 i = 0; i < prescriptionIds.length; i++) {
            if (prescriptions[prescriptionIds[i]].booking_id == booking_id) {
                temp[count] = prescriptionIds[i];
                count++;
            }
        }

        uint256[] memory result = new uint256[](count);
        for (uint256 i = 0; i < count; i++) {
            result[i] = temp[i];
        }

        return result;
    }
}
