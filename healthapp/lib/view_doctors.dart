import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:healthapp/view_schedule.dart';
import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';

class ViewDoctorsPage extends StatefulWidget {
  const ViewDoctorsPage({super.key});

  @override
  State<ViewDoctorsPage> createState() => _ViewDoctorsPageState();
}

class _ViewDoctorsPageState extends State<ViewDoctorsPage> {
  List doctors = [];
  bool _loading = true;
  String? baseUrl;

  @override
  void initState() {
    super.initState();
    _fetchDoctors();
  }

  Future<void> _fetchDoctors() async {
    setState(() => _loading = true);

    final sh = await SharedPreferences.getInstance();
     baseUrl = sh.getString("url") ?? "";

    try {
      final response = await http.get(
        Uri.parse("$baseUrl/myapp/patient_view_doctors/"),
      );

      if (response.statusCode == 200) {
        final data = json.decode(response.body);
        if (data['success'] == true) {
          setState(() {
            doctors = data['doctors'];
          });
        }
      } else {
        print("Server error: ${response.statusCode}");
      }
    } catch (e) {
      print("Error fetching doctors: $e");
    }

    setState(() => _loading = false);
  }

  String _safeString(dynamic value, [String defaultValue = "N/A"]) {
    if (value == null) return defaultValue;
    return value.toString();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.grey[50],
      appBar: AppBar(
        elevation: 0,
        title: const Text(
          "Doctors",
          style: TextStyle(fontWeight: FontWeight.w600, fontSize: 22),
        ),
        backgroundColor: const Color(0xFF1E88E5),
        foregroundColor: Colors.white,
      ),
      body: _loading
          ? _buildLoading()
          : doctors.isEmpty
          ? _buildEmptyState()
          : _buildDoctorList(),
    );
  }

  Widget _buildLoading() {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          const CircularProgressIndicator(
            valueColor: AlwaysStoppedAnimation<Color>(Color(0xFF1E88E5)),
          ),
          const SizedBox(height: 16),
          Text(
            "Loading doctors...",
            style: TextStyle(color: Colors.grey[600], fontSize: 16),
          ),
        ],
      ),
    );
  }

  Widget _buildEmptyState() {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Icon(Icons.person_outline, size: 80, color: Colors.grey[400]),
          const SizedBox(height: 16),
          Text(
            "No doctors found",
            style: TextStyle(
              fontSize: 18,
              fontWeight: FontWeight.w500,
              color: Colors.grey[700],
            ),
          ),
          const SizedBox(height: 8),
          Text(
            "Please check back later",
            style: TextStyle(fontSize: 14, color: Colors.grey[500]),
          ),
        ],
      ),
    );
  }

  Widget _buildDoctorList() {
    return ListView.builder(
      padding: const EdgeInsets.all(12),
      itemCount: doctors.length,
      itemBuilder: (context, index) {
        final doc = doctors[index];
        final status = _safeString(doc['Department']);

        return Card(
          margin: const EdgeInsets.only(bottom: 12),
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(16),
          ),
          elevation: 3,
          color: Colors.white,
          child: Padding(
            padding: const EdgeInsets.all(16),
            child: Column(
              children: [
                Row(
                  children: [
                    CircleAvatar(
                      radius: 40,
                      backgroundImage: doc['photo'] != null &&
                          doc['photo'].toString().isNotEmpty
                          ? NetworkImage("$baseUrl${doc['photo']}")
                          : null,
                      child: (doc['photo'] == null ||
                          doc['photo'].toString().isEmpty)
                          ? const Icon(Icons.person, size: 40)
                          : null,
                    ),
                    const SizedBox(width: 16),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            "${_safeString(doc['Firstname'])} ${_safeString(doc['Lastname'])}",
                            style: const TextStyle(
                                fontSize: 18, fontWeight: FontWeight.w700),
                          ),
                          const SizedBox(height: 4),
                          Text("Department: ${_safeString(doc['Department'])}"),
                          Text("Qualification: ${_safeString(doc['Qualification'])}"),
                          Text("Experience: ${_safeString(doc['Exprience'])}"),
                          Text("Email: ${_safeString(doc['Email'])}"),
                          Text("Phone: ${_safeString(doc['Phoneno'])}"),
                          Text("Gender: ${_safeString(doc['Gender'])}"),
                          Text("Place: ${_safeString(doc['place'])}"),
                          Text("DOB: ${_safeString(doc['Dob'])}"),
                        ],
                      ),
                    ),
                  ],
                ),

                const SizedBox(height: 12),

                // ⭐ VIEW SCHEDULE BUTTON
                Align(
                  alignment: Alignment.centerRight,
                  child: ElevatedButton.icon(
                    style: ElevatedButton.styleFrom(
                      backgroundColor: const Color(0xFF1E88E5),
                      shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(12),
                      ),
                    ),
                    icon: const Icon(Icons.calendar_month, color: Colors.white),
                    label: const Text(
                      "View Schedules",
                      style: TextStyle(color: Colors.white),
                    ),
                    onPressed: () {
                      Navigator.push(
                        context,
                        MaterialPageRoute(
                          builder: (context) => ViewSchedulesPage(
                            doctorId: doc['id'],
                          ),
                        ),
                      );
                    },
                  ),
                ),
              ],
            ),
          ),
        );

      },
    );
  }
}
