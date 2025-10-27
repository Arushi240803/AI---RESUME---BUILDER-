async function generateResume() {
  const name = document.getElementById('name').value;
  const skills = document.getElementById('skills').value;
  const experience = document.getElementById('experience').value;
  const output = document.getElementById('resume-output');

  output.textContent = "⏳ Generating your AI resume... please wait.";

  try {
    const response = await fetch("/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name, skills, experience })
    });

    const data = await response.json();
    output.textContent = " AI-Generated Resume:\n\n" + data.resume;

  } catch (err) {
    output.textContent = " Error: " + err.message;
    console.error(err);
  }
}
