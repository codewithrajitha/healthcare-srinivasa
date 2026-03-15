// import 'dart:convert';
// import 'package:flutter/material.dart';
// import 'package:healthapp/complaint.dart';
// import 'package:http/http.dart' as http;
// import 'package:shared_preferences/shared_preferences.dart';
//
//
// class ComplaintView extends StatefulWidget {
//   const ComplaintView({super.key});
//
//   @override
//   State<ComplaintView> createState() =>
//       _ComplaintViewState();
// }
//
// class _ComplaintViewState extends State<ComplaintView> {
//   List complaints = [];
//   bool isLoading = true;
//
//   // 🔹 Fetch complaint data from Django
//   Future<void> fetchComplaints() async {
//     try {
//       SharedPreferences sh = await SharedPreferences.getInstance();
//       String urls = sh.getString('url').toString();
//       String lid = sh.getString('lid').toString();
//
//       final response = await http.post(
//         Uri.parse("$urls/myapp/user_complaint_view/"),
//         body: {'lid': lid},
//       );
//
//       if (response.statusCode == 200) {
//         final jsonData = jsonDecode(response.body);
//
//         if (jsonData['status'] == 'ok') {
//           setState(() {
//             complaints = jsonData['data'];
//             isLoading = false;
//           });
//         } else {
//           setState(() {
//             isLoading = false;
//             complaints = [];
//           });
//         }
//       } else {
//         throw Exception('Failed to load complaints');
//       }
//     } catch (e) {
//       setState(() {
//         isLoading = false;
//       });
//       ScaffoldMessenger.of(context).showSnackBar(
//         SnackBar(content: Text("Error: $e")),
//       );
//     }
//   }
//
//   @override
//   void initState() {
//     super.initState();
//     fetchComplaints();
//   }
//
//   @override
//   Widget build(BuildContext context) {
//     return Scaffold(
//       appBar: AppBar(
//         title: const Text("View Complaints"),
//         backgroundColor: Colors.blue,
//       ),
//       body: isLoading
//           ? const Center(child: CircularProgressIndicator())
//           : complaints.isEmpty
//           ? const Center(child: Text("No complaints found"))
//           : RefreshIndicator(
//         onRefresh: fetchComplaints,
//         child: ListView.builder(
//           padding: const EdgeInsets.all(12),
//           itemCount: complaints.length,
//           itemBuilder: (context, index) {
//             final item = complaints[index];
//             return Card(
//               elevation: 4,
//               margin: const EdgeInsets.symmetric(vertical: 8),
//               shape: RoundedRectangleBorder(
//                 borderRadius: BorderRadius.circular(12),
//               ),
//               child: Padding(
//                 padding: const EdgeInsets.all(16),
//                 child: Column(
//                   crossAxisAlignment: CrossAxisAlignment.start,
//                   children: [
//                     Text(
//                       "Date: ${item['date']}",
//                       style: const TextStyle(
//                         fontWeight: FontWeight.bold,
//                         color: Colors.grey,
//                       ),
//                     ),
//                     const SizedBox(height: 6),
//                     const Text(
//                       "Complaint:",
//                       style: TextStyle(
//                         fontWeight: FontWeight.bold,
//                         fontSize: 16,
//                       ),
//                     ),
//                     Text(item['Complaints']),
//                     const SizedBox(height: 10),
//                     const Text(
//                       "Reply:",
//                       style: TextStyle(
//                         fontWeight: FontWeight.bold,
//                         fontSize: 16,
//                       ),
//                     ),
//                     Text(
//                       item['reply'].isNotEmpty
//                           ? item['reply']
//                           : "No reply yet",
//                       style: TextStyle(
//                         color: item['reply'].isNotEmpty
//                             ? Colors.black
//                             : Colors.redAccent,
//                       ),
//                     ),
//                   ],
//                 ),
//               ),
//             );
//           },
//         ),
//       ),
//       floatingActionButton: FloatingActionButton(
//         onPressed: () async {
//           // Go to Add Complaint Page
//           bool? added = await Navigator.push(
//             context,
//             MaterialPageRoute(builder: (context) => const ComplaintForm()),
//           );
//
//           if (added == true) {
//             fetchComplaints(); // refresh list when a new complaint is added
//           }
//         },
//         backgroundColor: Colors.blue,
//         child: const Icon(Icons.add_comment),
//       ),
//     );
//   }
// }
//***********************************************************************************************************************
import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:healthapp/complaint.dart';
import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';

class ComplaintView extends StatefulWidget {
  const ComplaintView({super.key});

  @override
  State<ComplaintView> createState() => _ComplaintViewState();
}

class _ComplaintViewState extends State<ComplaintView> {
  List complaints = [];
  bool isLoading = true;

  // 🔹 Fetch complaint data from Django
  Future<void> fetchComplaints() async {
    try {
      SharedPreferences sh = await SharedPreferences.getInstance();
      String urls = sh.getString('url').toString();
      String lid = sh.getString('lid').toString();

      final response = await http.post(
        Uri.parse("$urls/myapp/user_complaint_view/"),
        body: {'lid': lid},
      );

      if (response.statusCode == 200) {
        final jsonData = jsonDecode(response.body);

        if (jsonData['status'] == 'ok') {
          setState(() {
            complaints = jsonData['data'];
            isLoading = false;
          });
        } else {
          setState(() {
            isLoading = false;
            complaints = [];
          });
        }
      } else {
        throw Exception('Failed to load complaints');
      }
    } catch (e) {
      setState(() {
        isLoading = false;
      });
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text("Error: $e")),
      );
    }
  }

  @override
  void initState() {
    super.initState();
    fetchComplaints();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text(
          "My Complaints",
          style: TextStyle(
            fontSize: 20,
            fontWeight: FontWeight.w600,
            color: Colors.white,
          ),
        ),
        backgroundColor: Colors.indigo[800],
        centerTitle: true,
        elevation: 0,
      ),
      backgroundColor: Colors.grey[50],
      body: isLoading
          ? Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            CircularProgressIndicator(
              color: Colors.indigo[800],
            ),
            SizedBox(height: 20),
            Text(
              "Loading complaints...",
              style: TextStyle(
                color: Colors.grey[600],
                fontSize: 16,
              ),
            ),
          ],
        ),
      )
          : complaints.isEmpty
          ? Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(
              Icons.inbox_outlined,
              size: 80,
              color: Colors.grey[300],
            ),
            SizedBox(height: 20),
            Text(
              "No complaints yet",
              style: TextStyle(
                fontSize: 20,
                color: Colors.grey[600],
                fontWeight: FontWeight.w500,
              ),
            ),
            SizedBox(height: 10),
            Text(
              "Your complaints will appear here",
              style: TextStyle(
                color: Colors.grey[500],
              ),
            ),
          ],
        ),
      )
          : RefreshIndicator(
        onRefresh: fetchComplaints,
        color: Colors.indigo[800],
        child: ListView.builder(
          padding: const EdgeInsets.all(16),
          itemCount: complaints.length,
          itemBuilder: (context, index) {
            final item = complaints[index];
            return Container(
              margin: EdgeInsets.only(bottom: 16),
              decoration: BoxDecoration(
                color: Colors.white,
                borderRadius: BorderRadius.circular(12),
                boxShadow: [
                  BoxShadow(
                    color: Colors.black.withOpacity(0.08),
                    blurRadius: 12,
                    offset: Offset(0, 4),
                  ),
                ],
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  // Header with date
                  Container(
                    padding: EdgeInsets.all(16),
                    decoration: BoxDecoration(
                      color: Colors.indigo[50],
                      borderRadius: BorderRadius.only(
                        topLeft: Radius.circular(12),
                        topRight: Radius.circular(12),
                      ),
                    ),
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        Row(
                          children: [
                            Icon(
                              Icons.calendar_today,
                              size: 16,
                              color: Colors.indigo[800],
                            ),
                            SizedBox(width: 8),
                            Text(
                              "Date: ${item['date']}",
                              style: TextStyle(
                                fontWeight: FontWeight.w600,
                                color: Colors.indigo[800],
                              ),
                            ),
                          ],
                        ),
                        Container(
                          padding: EdgeInsets.symmetric(
                              horizontal: 12, vertical: 4),
                          decoration: BoxDecoration(
                            color: item['reply'].isNotEmpty
                                ? Colors.green[50]
                                : Colors.orange[50],
                            borderRadius: BorderRadius.circular(20),
                            border: Border.all(
                              color: item['reply'].isNotEmpty
                                  ? Colors.green[100]!
                                  : Colors.orange[100]!,
                            ),
                          ),
                          child: Text(
                            item['reply'].isNotEmpty
                                ? "Answered"
                                : "Pending",
                            style: TextStyle(
                              fontSize: 12,
                              color: item['reply'].isNotEmpty
                                  ? Colors.green[700]
                                  : Colors.orange[700],
                              fontWeight: FontWeight.w500,
                            ),
                          ),
                        ),
                      ],
                    ),
                  ),

                  // Complaint section
                  Padding(
                    padding: EdgeInsets.all(16),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Row(
                          children: [
                            Icon(
                              Icons.report_problem_outlined,
                              size: 18,
                              color: Colors.grey[600],
                            ),
                            SizedBox(width: 8),
                            Text(
                              "Complaint:",
                              style: TextStyle(
                                fontWeight: FontWeight.w600,
                                fontSize: 16,
                                color: Colors.grey[800],
                              ),
                            ),
                          ],
                        ),
                        SizedBox(height: 8),
                        Container(
                          padding: EdgeInsets.all(12),
                          decoration: BoxDecoration(
                            color: Colors.grey[50],
                            borderRadius: BorderRadius.circular(8),
                          ),
                          child: Text(
                            item['Complaints'],
                            style: TextStyle(
                              fontSize: 15,
                              color: Colors.grey[700],
                              height: 1.4,
                            ),
                          ),
                        ),
                        SizedBox(height: 16),

                        // Reply section
                        Row(
                          children: [
                            Icon(
                              Icons.reply_outlined,
                              size: 18,
                              color: Colors.grey[600],
                            ),
                            SizedBox(width: 8),
                            Text(
                              "Reply:",
                              style: TextStyle(
                                fontWeight: FontWeight.w600,
                                fontSize: 16,
                                color: Colors.grey[800],
                              ),
                            ),
                          ],
                        ),
                        SizedBox(height: 8),
                        Container(
                          padding: EdgeInsets.all(12),
                          decoration: BoxDecoration(
                            color: item['reply'].isNotEmpty
                                ? Colors.blue[50]
                                : Colors.grey[50],
                            borderRadius: BorderRadius.circular(8),
                            border: Border.all(
                              color: item['reply'].isNotEmpty
                                  ? Colors.blue[100]!
                                  : Colors.grey[200]!,
                              width: 1,
                            ),
                          ),
                          child: Text(
                            item['reply'].isNotEmpty
                                ? item['reply']
                                : "No reply yet",
                            style: TextStyle(
                              fontSize: 15,
                              color: item['reply'].isNotEmpty
                                  ? Colors.grey[700]
                                  : Colors.grey[500],
                              height: 1.4,
                              fontStyle: item['reply'].isNotEmpty
                                  ? FontStyle.normal
                                  : FontStyle.italic,
                            ),
                          ),
                        ),

                        // Security footer
                        SizedBox(height: 16),
                      ],
                    ),
                  ),
                ],
              ),
            );
          },
        ),
      ),
      floatingActionButton: FloatingActionButton(
        onPressed: () async {
          // Go to Add Complaint Page
          bool? added = await Navigator.push(
            context,
            MaterialPageRoute(builder: (context) => const ComplaintForm()),
          );

          if (added == true) {
            fetchComplaints(); // refresh list when a new complaint is added
          }
        },
        backgroundColor: Colors.indigo[800],
        child: const Icon(
          Icons.add_comment,
          color: Colors.white,
        ),
        elevation: 4,
      ),
    );
  }
}
