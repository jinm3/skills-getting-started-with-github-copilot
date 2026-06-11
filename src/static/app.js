document.addEventListener("DOMContentLoaded", () => {
  const activitiesList = document.getElementById("activities-list");
  const refreshIndicator = document.getElementById("activities-refresh-indicator");
  const activitySelect = document.getElementById("activity");
  const signupForm = document.getElementById("signup-form");
  const messageDiv = document.getElementById("message");

  const activityMeta = {
    "Chess Club": { icon: "♟", theme: "theme-chess" },
    "Programming Class": { icon: "💻", theme: "theme-programming" },
    "Gym Class": { icon: "🏋", theme: "theme-gym" },
    "Basketball Team": { icon: "🏀", theme: "theme-basketball" },
    "Soccer Club": { icon: "⚽", theme: "theme-soccer" },
    "Art Studio": { icon: "🎨", theme: "theme-art" },
    "Drama Society": { icon: "🎭", theme: "theme-drama" },
    "Math Olympiad": { icon: "∑", theme: "theme-math" },
    "Debate Team": { icon: "🎙", theme: "theme-debate" },
  };

  // Function to fetch activities from API
  async function fetchActivities() {
    if (refreshIndicator) {
      refreshIndicator.classList.remove("hidden");
    }

    activitiesList.classList.add("loading");

    try {
      const response = await fetch("/activities", { cache: "no-store" });
      if (!response.ok) {
        throw new Error("Failed to fetch activities");
      }

      const activities = await response.json();

      // Clear loading message
      activitiesList.innerHTML = "";
      activitySelect.innerHTML = '<option value="">-- Select an activity --</option>';

      // Populate activities list
      Object.entries(activities).forEach(([name, details]) => {
        const meta = activityMeta[name] || { icon: "•", theme: "theme-default" };
        const activityCard = document.createElement("div");
        activityCard.className = `activity-card ${meta.theme}`;

        const spotsLeft = details.max_participants - details.participants.length;
        const participantsMarkup = details.participants.length
          ? `<ul class="participants-list">${details.participants
              .map(
                (participant) =>
                  `<li class="participant-item">\n` +
                  `  <span class="participant-email">${participant}</span>\n` +
                  `  <button class="participant-remove-btn" type="button" data-activity="${name}" data-email="${participant}" aria-label="Unregister ${participant}">&#128465;</button>\n` +
                  `</li>`
              )
              .join("")}</ul>`
          : '<p class="participants-empty">No participants yet.</p>';

        activityCard.innerHTML = `
          <div class="activity-title-row">
            <span class="activity-icon" aria-hidden="true">${meta.icon}</span>
            <h4>${name}</h4>
          </div>
          <p>${details.description}</p>
          <p><strong>Schedule:</strong> ${details.schedule}</p>
          <p><strong>Availability:</strong> ${spotsLeft} spots left</p>
          <div class="participants-section">
            <p><strong>Participants:</strong></p>
            ${participantsMarkup}
          </div>
        `;

        activitiesList.appendChild(activityCard);

        // Add option to select dropdown
        const option = document.createElement("option");
        option.value = name;
        option.textContent = name;
        activitySelect.appendChild(option);
      });
    } catch (error) {
      activitiesList.innerHTML = "<p>Failed to load activities. Please try again later.</p>";
      console.error("Error fetching activities:", error);
    } finally {
      activitiesList.classList.remove("loading");
      if (refreshIndicator) {
        refreshIndicator.classList.add("hidden");
      }
    }
  }

  async function unregisterParticipant(activity, email) {
    try {
      const response = await fetch(
        `/activities/${encodeURIComponent(activity)}/participants?email=${encodeURIComponent(email)}`,
        {
          method: "DELETE",
        }
      );

      const result = await response.json();

      if (response.ok) {
        messageDiv.textContent = result.message;
        messageDiv.className = "success";
      } else {
        messageDiv.textContent = result.detail || "Could not unregister participant";
        messageDiv.className = "error";
      }

      messageDiv.classList.remove("hidden");

      setTimeout(() => {
        messageDiv.classList.add("hidden");
      }, 5000);

      if (response.ok) {
        await fetchActivities();
      }
    } catch (error) {
      messageDiv.textContent = "Failed to unregister participant. Please try again.";
      messageDiv.className = "error";
      messageDiv.classList.remove("hidden");
      console.error("Error unregistering participant:", error);
    }
  }

  // Handle form submission
  signupForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const email = document.getElementById("email").value;
    const activity = document.getElementById("activity").value;

    try {
      const response = await fetch(
        `/activities/${encodeURIComponent(activity)}/signup?email=${encodeURIComponent(email)}`,
        {
          method: "POST",
        }
      );

      const result = await response.json();

      if (response.ok) {
        messageDiv.textContent = result.message;
        messageDiv.className = "success";
        signupForm.reset();
        await fetchActivities();
      } else {
        messageDiv.textContent = result.detail || "An error occurred";
        messageDiv.className = "error";
      }

      messageDiv.classList.remove("hidden");

      // Hide message after 5 seconds
      setTimeout(() => {
        messageDiv.classList.add("hidden");
      }, 5000);
    } catch (error) {
      messageDiv.textContent = "Failed to sign up. Please try again.";
      messageDiv.className = "error";
      messageDiv.classList.remove("hidden");
      console.error("Error signing up:", error);
    }
  });

  activitiesList.addEventListener("click", async (event) => {
    const removeButton = event.target.closest(".participant-remove-btn");
    if (!removeButton) {
      return;
    }

    const { activity, email } = removeButton.dataset;
    if (!activity || !email) {
      return;
    }

    const confirmed = window.confirm(
      `Unregister ${email} from ${activity}?`
    );

    if (!confirmed) {
      return;
    }

    await unregisterParticipant(activity, email);
  });

  // Initialize app
  fetchActivities();
});
