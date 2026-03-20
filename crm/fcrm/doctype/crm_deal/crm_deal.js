// Copyright (c) 2023, Frappe Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt

frappe.ui.form.on("CRM Deal", {
  refresh(frm) {
    frm.add_web_link(`/crm/deals/${frm.doc.name}`, __("Open in Portal"));

    // Add Risk Assessment summary to sidebar
    add_risk_assessment_sidebar(frm);
  },

  // Refresh risk assessment when document is saved
  after_save: function(frm) {
    add_risk_assessment_sidebar(frm);
  },

  update_total: function (frm) {
    let total = 0;
    let total_qty = 0;
    let net_total = 0;
    frm.doc.products.forEach((d) => {
      total += d.amount;
      total_qty += d.qty;
      net_total += d.net_amount;
    });

    frappe.model.set_value(frm.doctype, frm.docname, "total", total);
    frappe.model.set_value(
      frm.doctype,
      frm.docname,
      "net_total",
      net_total || total,
    );
  },
});

frappe.ui.form.on("CRM Products", {
  products_add: function (frm, cdt, cdn) {
    frm.trigger("update_total");
  },
  products_remove: function (frm, cdt, cdn) {
    frm.trigger("update_total");
  },
  product_code: function (frm, cdt, cdn) {
    let d = frappe.get_doc(cdt, cdn);
    frappe.model.set_value(cdt, cdn, "product_name", d.product_code);
  },
  rate: function (frm, cdt, cdn) {
    let d = frappe.get_doc(cdt, cdn);
    if (d.rate && d.qty) {
      frappe.model.set_value(cdt, cdn, "amount", d.rate * d.qty);
    }
    frm.trigger("update_total");
  },
  qty: function (frm, cdt, cdn) {
    let d = frappe.get_doc(cdt, cdn);
    if (d.rate && d.qty) {
      frappe.model.set_value(cdt, cdn, "amount", d.rate * d.qty);
    }
    frm.trigger("update_total");
  },
  discount_percentage: function (frm, cdt, cdn) {
    let d = frappe.get_doc(cdt, cdn);
    if (d.discount_percentage && d.amount) {
      discount_amount = (d.discount_percentage / 100) * d.amount;
      frappe.model.set_value(cdt, cdn, "discount_amount", discount_amount);
      frappe.model.set_value(
        cdt,
        cdn,
        "net_amount",
        d.amount - discount_amount,
      );
    }
    frm.trigger("update_total");
  },
});

function add_risk_assessment_sidebar(frm) {
  // Only show if we have risk data
  if (!frm.doc.total_risk_score && frm.doc.total_risk_score !== 0) {
    return;
  }

  // Remove existing risk assessment section if present
  frm.sidebar.find('.risk-assessment-sidebar').remove();

  // Get risk level and color
  const risk_level = frm.doc.risk_level || 'Not Assessed';
  const total_score = frm.doc.total_risk_score || 0;

  let risk_color = '#6c757d'; // Gray default
  if (risk_level === 'Low Risk') {
    risk_color = '#28a745'; // Green
  } else if (risk_level === 'Medium Risk') {
    risk_color = '#ffc107'; // Yellow/Orange
  } else if (risk_level === 'High Risk') {
    risk_color = '#dc3545'; // Red
  }

  // Build HTML for risk assessment card
  const html = `
    <div class="risk-assessment-sidebar" style="margin-bottom: 15px; padding: 15px; background: var(--control-bg); border-radius: 8px; border: 1px solid var(--border-color);">
      <div style="margin-bottom: 12px;">
        <div style="font-size: 11px; font-weight: 600; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 8px;">
          Risk Assessment
        </div>

        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 15px;">
          <div>
            <div style="font-size: 32px; font-weight: 700; line-height: 1; color: var(--text-color);">
              ${total_score}<span style="font-size: 16px; color: var(--text-muted);">/100</span>
            </div>
            <div style="font-size: 11px; color: var(--text-muted); margin-top: 4px;">Total Score</div>
          </div>
          <div style="text-align: right;">
            <div style="display: inline-block; padding: 6px 12px; background: ${risk_color}; color: white; border-radius: 4px; font-size: 13px; font-weight: 600;">
              ${risk_level}
            </div>
          </div>
        </div>

        <div style="margin-bottom: 8px;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
            <span style="font-size: 12px; color: var(--text-muted);">Identity Stability</span>
            <span style="font-size: 13px; font-weight: 600;">${frm.doc.identity_stability_score || 0}/15</span>
          </div>
          <div style="height: 4px; background: var(--bg-color); border-radius: 2px; overflow: hidden;">
            <div style="height: 100%; width: ${((frm.doc.identity_stability_score || 0) / 15 * 100)}%; background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);"></div>
          </div>
        </div>

        <div style="margin-bottom: 8px;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
            <span style="font-size: 12px; color: var(--text-muted);">Income Stability</span>
            <span style="font-size: 13px; font-weight: 600;">${frm.doc.income_stability_score || 0}/20</span>
          </div>
          <div style="height: 4px; background: var(--bg-color); border-radius: 2px; overflow: hidden;">
            <div style="height: 100%; width: ${((frm.doc.income_stability_score || 0) / 20 * 100)}%; background: linear-gradient(90deg, #f093fb 0%, #f5576c 100%);"></div>
          </div>
        </div>

        <div style="margin-bottom: 8px;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
            <span style="font-size: 12px; color: var(--text-muted);">Payment Capacity</span>
            <span style="font-size: 13px; font-weight: 600;">${frm.doc.payment_capacity_score || 0}/20</span>
          </div>
          <div style="height: 4px; background: var(--bg-color); border-radius: 2px; overflow: hidden;">
            <div style="height: 100%; width: ${((frm.doc.payment_capacity_score || 0) / 20 * 100)}%; background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);"></div>
          </div>
        </div>

        <div style="margin-bottom: 8px;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
            <span style="font-size: 12px; color: var(--text-muted);">Existing Liabilities</span>
            <span style="font-size: 13px; font-weight: 600;">${frm.doc.existing_liabilities_score || 0}/15</span>
          </div>
          <div style="height: 4px; background: var(--bg-color); border-radius: 2px; overflow: hidden;">
            <div style="height: 100%; width: ${((frm.doc.existing_liabilities_score || 0) / 15 * 100)}%; background: linear-gradient(90deg, #43e97b 0%, #38f9d7 100%);"></div>
          </div>
        </div>

        <div style="margin-bottom: 8px;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
            <span style="font-size: 12px; color: var(--text-muted);">Surety Strength</span>
            <span style="font-size: 13px; font-weight: 600;">${frm.doc.surety_strength_score || 0}/20</span>
          </div>
          <div style="height: 4px; background: var(--bg-color); border-radius: 2px; overflow: hidden;">
            <div style="height: 100%; width: ${((frm.doc.surety_strength_score || 0) / 20 * 100)}%; background: linear-gradient(90deg, #fa709a 0%, #fee140 100%);"></div>
          </div>
        </div>

        <div style="margin-bottom: 0;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
            <span style="font-size: 12px; color: var(--text-muted);">References</span>
            <span style="font-size: 13px; font-weight: 600;">${frm.doc.references_score || 0}/10</span>
          </div>
          <div style="height: 4px; background: var(--bg-color); border-radius: 2px; overflow: hidden;">
            <div style="height: 100%; width: ${((frm.doc.references_score || 0) / 10 * 100)}%; background: linear-gradient(90deg, #30cfd0 0%, #330867 100%);"></div>
          </div>
        </div>
      </div>
    </div>
  `;

  // Add to sidebar - try multiple insertion points
  // First, try to find the sidebar wrapper
  let inserted = false;

  // Try inserting after the last collapsible section
  const lastSection = $('.form-sidebar .form-sidebar-stats, .form-sidebar .form-links').last();
  if (lastSection.length) {
    $(html).insertAfter(lastSection);
    inserted = true;
  }

  // If that didn't work, try the form-sidebar directly
  if (!inserted) {
    const sidebar = $('.form-sidebar');
    if (sidebar.length) {
      sidebar.append(html);
      inserted = true;
    }
  }

  // Last resort: use frm.sidebar
  if (!inserted && frm.sidebar) {
    frm.sidebar.append(html);
  }
}
